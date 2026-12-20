"""Tests for the stateful pwn session, remote ELF, and FSOP helpers."""

from __future__ import annotations

import socket
import threading
from pathlib import Path

import pytest

from ctf_hunter_mcp.learning import _technique_spec_playbook
from ctf_hunter_mcp.pwn_ops import (
    ELFImage,
    PwnSession,
    fsop_payload,
    find_libc_base,
    normalize_target,
    parse_target,
    struct_offsets,
)
from ctf_hunter_mcp.tools import _validate_target

LIBC = Path("/usr/lib/x86_64-linux-gnu/libc.so.6")


def test_target_forms():
    assert normalize_target("host:1337") == "tcp://host:1337"
    assert normalize_target("tcp://1.2.3.4:9") == "tcp://1.2.3.4:9"
    assert normalize_target("ssl://example.com:443") == "ssl://example.com:443"
    assert normalize_target("https://example.com") == "https://example.com:443"
    assert normalize_target("[::1]:1337") == "tcp://[::1]:1337"
    assert normalize_target("ncat --ssl example.com 1337") == "ssl://example.com:1337"
    assert parse_target("host:1337")["port"] == 1337
    with pytest.raises(Exception):
        normalize_target("not a target")


def test_validate_target_accepts_ncat_and_tcp():
    assert _validate_target("ncat --ssl example.com 1337") == "ssl://example.com:1337"
    assert _validate_target("host:1337") == "tcp://host:1337"
    assert _validate_target("") == ""


def _loaded_libc_image(path: Path):
    image = ELFImage.from_file(path)
    raw = path.read_bytes()
    max_vaddr = max(
        ph["vaddr"] + ph["memsz"] for ph in image.phdrs if ph["type"] == 1
    )
    memory = bytearray(max_vaddr)
    for ph in image.phdrs:
        if ph["type"] != 1:
            continue
        memory[ph["vaddr"]: ph["vaddr"] + ph["filesz"]] = raw[
            ph["offset"]: ph["offset"] + ph["filesz"]
        ]
    return image, bytes(memory)


@pytest.mark.skipif(not LIBC.is_file(), reason="local libc not available")
def test_elf_symbols_and_fsop_payload():
    image, _ = _loaded_libc_image(LIBC)
    symbols = image.resolve(["system", "_IO_wfile_jumps", "_IO_2_1_stdout_"])
    assert symbols.get("system")
    assert symbols.get("_IO_wfile_jumps")
    assert symbols.get("_IO_2_1_stdout_")
    payload = fsop_payload(
        wfile_jumps=symbols["_IO_wfile_jumps"],
        system=symbols["system"],
        stdout=symbols["_IO_2_1_stdout_"],
    )
    assert payload["ok"] is True
    assert payload["length"] == 0x270
    assert payload["flags_bytes"] == b"  sh".hex()
    assert "doallocate" in str(payload["struct_offsets"])
    assert struct_offsets("_IO_jump_t")["_IO_jump_t"]["__doallocate"] == 0x68


@pytest.mark.skipif(not LIBC.is_file(), reason="local libc not available")
def test_find_libc_base_from_loaded_memory():
    image, memory = _loaded_libc_image(LIBC)
    base = 0x7F1234500000
    # A page well inside the first PT_LOAD is a valid leak.
    leak = base + 0x1000

    def read(addr: int, n: int) -> bytes:
        offset = addr - base
        if offset < 0 or offset + n > len(memory):
            raise ValueError("unmapped")
        return memory[offset: offset + n]

    assert find_libc_base(read, leak) == base


def test_pwn_session_round_trip(tmp_path: Path):
    server = socket.socket()
    server.bind(("127.0.0.1", 0))
    server.listen(1)
    port = server.getsockname()[1]

    def echo_once():
        conn, _ = server.accept()
        try:
            data = conn.recv(64)
            conn.sendall(b"echo:" + data)
        finally:
            conn.close()
            server.close()

    thread = threading.Thread(target=echo_once, daemon=True)
    thread.start()
    session = PwnSession.open(
        session_id="ps_test",
        name="echo",
        host="127.0.0.1",
        port=port,
        tls=False,
        timeout=2.0,
        log_path=tmp_path / "session.log",
    )
    try:
        assert session.send(b"hello") == 5
        assert session.recv_exact(10) == b"echo:hello"
        transcript = session.transcript_text()
        assert "SEND" in transcript and "RECV" in transcript
    finally:
        session.close()
    thread.join(timeout=2)


def test_technique_spec_playbook_is_flag_free():
    challenge = {"id": "ch_test", "name": "test"}
    classification = {"primary": "pwn", "signals": ["uaf"], "complexity": "medium"}
    playbook = _technique_spec_playbook(
        challenge,
        classification,
        {
            "name": "Test technique",
            "description": "A flag-free technique description.",
            "steps": [{"title": "Do it", "action": "Run the primitive."}],
        },
        source_url="",
    )
    assert playbook is not None
    assert playbook["verification"]["status"] == "tested"
    assert playbook["validation_status"] == "partially_verified"
    assert playbook["id"].startswith("learned-technique-")
    assert "AICA{" not in str(playbook)
