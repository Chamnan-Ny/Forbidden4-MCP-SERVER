"""Generic solvers for truncated LCGs, stack VMs, and classifier misses."""

from __future__ import annotations

import struct
from pathlib import Path

from ctf_hunter_mcp.classifier import classify
from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.lcg_attack import (
    decrypt_lcg_ciphertext,
    extract_lcg_params,
    solve_truncated_lcg,
)
from ctf_hunter_mcp.techniques.base import TechniqueContext
from ctf_hunter_mcp.techniques.reverse import reverse_stack_vm


def test_truncated_lcg_lattice_recovery_and_decrypt(tmp_path):
    modulus = 2**31 - 1
    multiplier = 1103515245
    increment = 12345
    leak_bits = 10
    seed = 123456789
    states = []
    state = seed
    for _ in range(12):
        states.append(state)
        state = (multiplier * state + increment) % modulus
    readings = [value >> leak_bits for value in states[:8]]
    solution = solve_truncated_lcg(
        modulus, multiplier, increment, leak_bits, readings
    )
    assert solution["seed"] == seed
    assert solution["states"][:8] == states[:8]

    params = {
        "modulus": modulus,
        "multiplier": multiplier,
        "increment": increment,
        "leak_bits": leak_bits,
        "readings": readings,
        "ciphertext": "",
    }
    parsed = extract_lcg_params(
        '{"m": %d, "a": %d, "c": %d, "leak_bits": %d, "readings": %s}'
        % (modulus, multiplier, increment, leak_bits, readings)
    )
    assert parsed and parsed["readings"] == readings
    plaintext = b"flag{lcg_lattice_ok}"
    import hashlib
    byte_width = (modulus.bit_length() + 7) // 8
    future = states[8:12]
    stream = b"".join(
        hashlib.sha256(value.to_bytes(byte_width, "big")).digest()
        for value in future
    )
    ciphertext = bytes(
        byte ^ stream[index % len(stream)]
        for index, byte in enumerate(plaintext)
    )
    variants = decrypt_lcg_ciphertext(
        states[7], params, ciphertext, configured_states=4
    )
    assert any(item["plaintext"] == plaintext for item in variants)


def test_truncated_lcg_technique_end_to_end(tmp_path):
    import hashlib
    import json
    import zipfile

    import pytest

    pytest.importorskip("fpylll")
    from ctf_hunter_mcp.config import Settings
    from ctf_hunter_mcp.db import Database
    from ctf_hunter_mcp.techniques.base import TechniqueContext
    from ctf_hunter_mcp.techniques.crypto import crypto_lcg_truncated

    modulus = 2**31 - 1
    multiplier = 1103515245
    increment = 12345
    leak_bits = 10
    seed = 424242
    states = []
    state = seed
    for _ in range(14):
        states.append(state)
        state = (multiplier * state + increment) % modulus
    readings = [value >> leak_bits for value in states[:8]]
    expected = b"flag{lcg_technique_zip_ok}"
    byte_width = (modulus.bit_length() + 7) // 8
    stream = b"".join(
        hashlib.sha256(value.to_bytes(byte_width, "big")).digest()
        for value in states[8:12]
    )
    ciphertext = bytes(
        byte ^ stream[index % len(stream)] for index, byte in enumerate(expected)
    ).hex()
    payload = {
        "modulus": modulus,
        "multiplier": multiplier,
        "increment": increment,
        "leak_bits": leak_bits,
        "keystream_states": 4,
        "readings": readings,
        "ciphertext": ciphertext,
    }
    ws = tmp_path / "ws"
    (ws / "attachments").mkdir(parents=True)
    archive_path = ws / "attachments" / "player.zip"
    with zipfile.ZipFile(archive_path, "w") as archive:
        archive.writestr("release/output.json", json.dumps(payload))
    settings = Settings(
        workspace=ws,
        challenges_dir=tmp_path / "c",
        reports_dir=tmp_path / "r",
        knowledge_dir=tmp_path / "k",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        max_analysis_mb=32,
    )
    db = Database(settings.db_path)
    challenge = db.create_challenge(
        name="lcg e2e",
        description="truncated LCG readings",
        category="crypto",
        flag_regex=r"flag\{[^}]+\}",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=ws,
        challenge_id="ch-lcg-test",
    )
    context = TechniqueContext(
        settings=settings,
        db=db,
        challenge=challenge,
        attachments=[{
            "name": "player.zip",
            "stored_path": str(archive_path),
            "sha256": "",
            "size": archive_path.stat().st_size,
            "kind": "archive",
        }],
        classification={"primary": "crypto", "secondary": []},
        run_id="run-lcg",
        budget={"allow_network": False, "allow_execution": False},
    )
    result = crypto_lcg_truncated(context)
    assert result.status == "ok"
    assert [item["value"] for item in result.candidates] == [expected.decode()]


def test_truncated_lcg_recovery_runs_in_worker_thread():
    import json
    import threading

    import pytest

    pytest.importorskip("fpylll")
    # Importing the technique module preloads fpylll/cysignals on the main
    # thread just like the MCP server import path.
    from ctf_hunter_mcp.techniques import crypto as _crypto  # noqa: F401
    from ctf_hunter_mcp.lcg_attack import solve_truncated_lcg

    modulus = 2**31 - 1
    multiplier = 1103515245
    increment = 12345
    leak_bits = 10
    seed = 987654321
    states = []
    state = seed
    for _ in range(8):
        states.append(state)
        state = (multiplier * state + increment) % modulus
    readings = [value >> leak_bits for value in states]
    box: dict = {}

    def worker() -> None:
        try:
            box["result"] = solve_truncated_lcg(
                modulus, multiplier, increment, leak_bits, readings
            )
        except Exception as exc:  # noqa: BLE001
            box["error"] = f"{type(exc).__name__}: {exc}"

    thread = threading.Thread(target=worker)
    thread.start()
    thread.join(timeout=30)
    assert "error" not in box, box.get("error")
    assert box["result"]["seed"] == seed
    assert json.dumps(box["result"])  # JSON-serializable report


def _elf_with_rodata(bytecode: bytes) -> bytes:
    import sys

    endian = "<" if sys.byteorder == "little" else ">"
    shstrtab = b"\x00.rodata\x00.shstrtab\x00"
    rodata_offset = 0x200
    shstrtab_offset = 0x400
    shoff = 0x80
    header = bytearray(64)
    header[0:4] = b"\x7fELF"
    header[4] = 2
    header[5] = 1
    header[6] = 1
    struct.pack_into(f"{endian}HHI", header, 16, 2, 62, 1)
    struct.pack_into(f"{endian}QQQ", header, 24, 0, 0, shoff)
    struct.pack_into(f"{endian}IHHHHHH", header, 48, 0, 64, 0, 0, 64, 3, 2)
    data = bytearray(shstrtab_offset + len(shstrtab))
    data[:64] = header
    data[rodata_offset:rodata_offset + len(bytecode)] = bytecode
    data[shstrtab_offset:shstrtab_offset + len(shstrtab)] = shstrtab
    # Section 0 (null), .rodata at index 1, .shstrtab at index 2.
    shdr_fmt = f"{endian}IIQQQQIIQQ"
    sections = [
        (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
        (1, 1, 2, 0, rodata_offset, len(bytecode), 0, 0, 1, 0),
        (9, 3, 0, 0, shstrtab_offset, len(shstrtab), 0, 0, 1, 0),
    ]
    for index, values in enumerate(sections):
        struct.pack_into(shdr_fmt, data, shoff + index * 64, *values)
    return bytes(data)


def _stack_vm_bytecode(text: str) -> bytes:
    program = bytearray()
    for index, char in enumerate(text.encode()):
        key = 0x5A
        value = ((char ^ key) + index) & 0xFF
        program.extend([1, index, 2, key, 3, 2, index, 4, 5, value])
    program.append(6)
    return bytes(program)


def test_reverse_stack_vm_symbolically_solves_bytecode(tmp_path):
    expected = "flag{vm_symbolic_ok}"
    bytecode = _stack_vm_bytecode(expected)
    elf = _elf_with_rodata(bytecode)
    ws = tmp_path / "ws"
    (ws / "attachments").mkdir(parents=True)
    artifact = ws / "attachments" / "vm.bin"
    artifact.write_bytes(elf)
    from ctf_hunter_mcp.config import Settings

    settings = Settings(
        workspace=ws,
        challenges_dir=tmp_path / "c",
        reports_dir=tmp_path / "r",
        knowledge_dir=tmp_path / "k",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        max_analysis_mb=32,
    )
    db = Database(settings.db_path)
    challenge = db.create_challenge(
        name="stack vm test",
        description="custom stack machine",
        category="reverse",
        flag_regex=r"flag\{[^}]+\}",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=ws,
        challenge_id="ch-vm-test",
    )
    context = TechniqueContext(
        settings=settings,
        db=db,
        challenge=challenge,
        attachments=[{
            "name": "vm.bin",
            "stored_path": str(artifact),
            "sha256": "",
            "size": artifact.stat().st_size,
            "kind": "elf",
        }],
        classification={"primary": "reverse", "secondary": []},
        run_id="run-vm",
        budget={"allow_network": False, "allow_execution": False},
    )
    result = reverse_stack_vm(context)
    assert result.status == "ok"
    assert [item["value"] for item in result.candidates] == [expected]


def test_placeholder_flag_is_not_strong_and_does_not_stop_solver(tmp_path):
    from ctf_hunter_mcp.config import Settings
    from ctf_hunter_mcp.db import Database
    from ctf_hunter_mcp.verification import is_placeholder_flag, verify

    assert is_placeholder_flag("HackCTF{...redacted...}")
    assert is_placeholder_flag("flag{your_flag_here}")
    assert is_placeholder_flag("CADT{password}")
    assert not is_placeholder_flag("HackCTF{real_looking_value}")
    assert not is_placeholder_flag("flag{password_is_weak_but_real}")

    ws = tmp_path / "ws"
    (ws / "attachments").mkdir(parents=True)
    artifact = ws / "attachments" / "chall.py"
    artifact.write_text('EXAMPLE = "HackCTF{...redacted...}"\n', encoding="utf-8")
    settings = Settings(
        workspace=ws,
        challenges_dir=tmp_path / "c",
        reports_dir=tmp_path / "r",
        knowledge_dir=tmp_path / "k",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )
    db = Database(settings.db_path)
    challenge = db.create_challenge(
        name="placeholder verify",
        description="truncated LCG challenge",
        category="crypto",
        flag_regex=r"HackCTF\{[^}]+\}",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=ws,
        challenge_id="ch-placeholder",
    )
    db.add_attachment(
        challenge["id"], name="chall.py", stored_path="attachments/chall.py",
        sha256="", size=artifact.stat().st_size, kind="text",
    )
    result = verify(
        db, settings, db.get_challenge("challenge" if False else "ch-placeholder"),
        "HackCTF{...redacted...}", source="attachment:chall.py", method="scan.raw",
    )
    assert result["placeholder"] is True
    assert result["status"] == "candidate"
    assert result["confidence"] < 0.5

    real = "HackCTF{real_flag_after_decoy}"
    (ws / "attachments" / "real.txt").write_text(real, encoding="utf-8")
    db.add_attachment(
        challenge["id"], name="real.txt", stored_path="attachments/real.txt",
        sha256="", size=len(real), kind="text",
    )
    real_result = verify(
        db, settings, db.get_challenge("ch-placeholder"), real,
        source="attachment:real.txt", method="scan.raw",
    )
    assert real_result["status"] == "strong_candidate"
    assert real_result["placeholder"] is False


def test_multistage_description_keeps_secondary_categories():
    result = classify(
        description=(
            "PCAP network capture, disk image, deleted file carving, log analysis and "
            "timeline forensics with a hidden steganography archive stage, nested "
            "archive, shared clues and encoded payload."
        ),
        attachments=[{"name": "outer.zip", "size": 1000, "kind": "archive"}],
        requested="auto",
    )
    assert result["primary"] == "forensics"
    assert "stego" in result["secondary"]
    hybrid = classify(
        description=(
            "Hybrid challenge: reverse engineering an ELF binary with a stack "
            "buffer overflow (pwn) and XOR encryption (crypto) protecting the payload."
        ),
        attachments=[{"name": "vuln.c", "size": 1000, "kind": "text"}],
        requested="auto",
    )
    assert hybrid["primary"] == "pwn"
    assert "reverse" in hybrid["secondary"]


def test_classifier_plural_forensics_and_pwn_filename():
    forensic = classify(
        description=(
            "TUCTF 2026 forensics/crypto. logged.zip contains debug.log with "
            "AES(TESTTESTTESTTEST)=0f04be80 and a 32-byte flag.enc."
        ),
        attachments=[{"name": "logged.zip", "size": 610, "kind": "archive"}],
        requested="auto",
    )
    assert forensic["primary"] == "forensics"
    pwn = classify(
        description="",
        attachments=[{"name": "pwnme", "size": 16080, "kind": "elf"}],
        requested="auto",
    )
    assert pwn["primary"] == "pwn"
