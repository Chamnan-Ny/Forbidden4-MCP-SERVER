"""Tests for the pwn recon gap-fill: seccomp, heap, ORW, cache, crash parsing."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.pwn_recon import (
    build_orw_chain,
    decode_bpf,
    guess_profiles,
    heap_sim,
    load_profile,
    parse_crash_report,
    parse_heap_log,
    save_profile,
    srop_frame,
    syscall_name,
)


def _allow_list_bpf(numbers: list[int]) -> list[tuple[int, int, int, int]]:
    """Build a seccomp-tools-style allow-list program for syscall numbers."""
    insns: list[tuple[int, int, int, int]] = [
        (0x20, 0, 0, 4),          # A = arch
        (0x15, 1, 0, 0xC000003E),  # if arch == x86_64 goto next+1
        (0x06, 0, 0, 0x80000000),  # else KILL
        (0x20, 0, 0, 0),          # A = sys_number
    ]
    for number in numbers:
        insns.append((0x15, 0, 1, number))  # if A != nr skip ALLOW
        insns.append((0x06, 0, 0, 0x7FFF0000))
    insns.append((0x06, 0, 0, 0x80000000))
    return insns


def test_decode_allow_list():
    result = decode_bpf(_allow_list_bpf([0, 1, 2, 257, 15, 60]))
    assert result["ok"]
    assert result["default_action"] == "KILL_PROCESS"
    assert set(result["allowed_names"]) >= {"read", "write", "open", "openat", "rt_sigreturn", "exit"}
    assert "execve" not in result["allowed_names"]
    assert any("ORW" in tip for tip in result["strategy"])
    assert syscall_name(257) == "openat"


def test_decode_arch_check():
    result = decode_bpf(_allow_list_bpf([0, 1]))
    assert result["ok"]
    assert result["allowed_count"] == 2


def test_heap_sim_koh_ker_offset():
    ops = [
        {"op": "malloc", "size": 0x20, "id": "A.obj"},
        {"op": "malloc", "size": 0x1000, "id": "C0"},
        {"op": "malloc", "size": 0x20, "id": "R0"},
        {"op": "malloc", "size": 0x20, "id": "G.obj"},
        {"op": "malloc", "size": 0x20, "id": "G.data"},
        {"op": "free", "id": "C0"},
        {"op": "free", "id": "A.obj"},
        {"op": "malloc", "size": 0x20, "id": "B.obj"},
        {"op": "malloc", "size": 0x20, "id": "B.data"},
        {"op": "malloc", "size": 0x20, "id": "R1"},
    ]
    result = heap_sim(ops)
    by_id = {chunk["id"]: chunk for chunk in result["chunks"]}
    assert by_id["R1"]["user"] - by_id["B.data"]["user"] == 0x30
    assert by_id["B.data"]["reused_from"] == "C0"


def test_heap_sim_tcache_reuse():
    result = heap_sim(
        [
            {"op": "malloc", "size": 0x20, "id": "A"},
            {"op": "free", "id": "A"},
            {"op": "malloc", "size": 0x20, "id": "B"},
        ]
    )
    by_id = {chunk["id"]: chunk for chunk in result["chunks"]}
    assert by_id["B"]["reused_from"] == "A"
    assert result["tcache"] == {}


def _profile() -> dict:
    return {
        "gadget_table": {
            "pop rdi; ret": [{"offset": 0x1000, "extra": 0}],
            "pop rsi; pop r15; ret": [{"offset": 0x1010, "extra": 1}],
            "xchg rdx, rax; ret": [{"offset": 0x1020, "extra": 0}],
            "pop rax; ret": [{"offset": 0x1030, "extra": 0}],
            "syscall; ret": [{"offset": 0x1040, "extra": 0}],
            "ret": [{"offset": 0x1050, "extra": 0}],
        }
    }


def test_orw_chain_layout():
    chain = build_orw_chain(_profile(), ["flag", "/flag"], chain_addr=0x7FFF00000000)
    assert chain["ok"]
    assert chain["gadgets"]["pop_rsi"] == "pop rsi; pop r15; ret"
    assert chain["gadgets"]["pop_rdx"] == ""
    assert chain["layout"]["paths"]["flag"] > 0x7FFF00000000
    assert chain["layout"]["buf"] > chain["layout"]["paths"]["/flag"]
    # The blob must contain the path strings after the chain.
    blob = bytes.fromhex(chain["blob_hex"])
    assert b"flag" in blob and b"/flag" in blob


def test_orw_chain_missing_gadget():
    profile = _profile()
    profile["gadget_table"].pop("syscall; ret")
    chain = build_orw_chain(profile, ["flag"], chain_addr=0x1000)
    assert not chain["ok"]
    assert "syscall" in chain["error"]


def test_parse_heap_log_adjacent():
    result = parse_heap_log(
        "ALLOC 0x1000 32\nALLOC 0x1030 4096\nALLOC 0x2040 32\nFREE 0x1000\n"
    )
    assert result["event_count"] == 4
    assert result["live_count"] == 2
    assert result["adjacent"][0]["delta"] == 0x1010
    assert result["adjacent"][0]["left_request"] == 4096
    assert result["live"][0]["chunk_size"] == 0x1010


def test_crash_report_raw_offset():
    parsed = parse_crash_report(
        "CRASH sig=11 addr=0x0 RIP=0xe5b07 RSP=0x7ff RBP=0x7ff RAX=0x0 "
        "RDI=0x1 RSI=0x0 RDX=0x0\n#0 0x1\n"
    )
    assert parsed["ok"]
    assert parsed["signal"] == 11
    assert any("raw" in item for item in parsed["diagnosis"])
    assert parsed["backtrace"] == ["#0 0x1"]


def test_crash_report_seccomp():
    parsed = parse_crash_report(
        "CRASH sig=31 addr=0x0 RIP=0x401000 RSP=0x7ff RBP=0x7ff RAX=0x0 "
        "RDI=0x0 RSI=0x0 RDX=0x0"
    )
    assert parsed["ok"]
    assert any("seccomp" in item.lower() for item in parsed["diagnosis"])


def test_srop_frame_registers():
    frame = srop_frame({"rax": 15, "rdi": 1, "rsp": 0x1234, "rip": 0x5678})
    assert len(frame) == 0xF8
    assert int.from_bytes(frame[0x68:0x70], "little") == 1  # rdi
    assert int.from_bytes(frame[0x90:0x98], "little") == 15  # rax
    assert int.from_bytes(frame[0xA0:0xA8], "little") == 0x1234  # rsp
    assert int.from_bytes(frame[0xA8:0xB0], "little") == 0x5678  # rip


def test_profile_cache_roundtrip(tmp_path: Path):
    settings = Settings(data_dir=tmp_path)
    profile = {
        "ok": True,
        "source": "test",
        "build_id": "deadbeef" * 5,
        "version": "GNU C Library (test)",
        "base": 0x7F0000000000,
        "delta": 0x212AC8,
        "symbols": {"environ": 0x219DE8},
        "gadgets": {"pop rdi; ret": {"offset": 0x1000, "extra": 0}},
        "gadget_table": {"pop rdi; ret": [{"offset": 0x1000, "extra": 0}]},
        "segments": [],
        "main_return_candidates": [],
        "created_at": "2026-12-04T00:00:00Z",
        "image": b"\x7fELF" + b"\x00" * 60,
    }
    save_profile(settings, profile)
    loaded = load_profile(settings, profile["build_id"])
    assert loaded
    assert loaded["symbols"]["environ"] == 0x219DE8
    assert Path(loaded["image_path"]).is_file()
    guesses = guess_profiles(settings, 0x7F0000000000 + 0x212AC8)
    assert any(item["key"] == profile["build_id"] for item in guesses)
