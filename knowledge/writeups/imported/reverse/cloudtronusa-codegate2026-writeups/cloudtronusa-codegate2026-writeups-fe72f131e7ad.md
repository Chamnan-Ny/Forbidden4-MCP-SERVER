# rev/oldschool

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-044D0E67664E4587`
> Repository: CloudTronUSA/codegate2026-writeups
> Original path: rev/oldschool.md
> Source: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/rev/oldschool.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

This is a remote reversing challenge. The attachment gives you a client, but the real task is to solve a sequence of challenge binaries served by the remote instance and submit the exact 64-byte input each binary expects. The challenge has three important parts: 1. The provided client speaks a small custom binary protocol to the server and receives one ELF per round. 2. Each ELF validates a 64-byte input: first 4 bytes: SHA-256 preimage check last 60 bytes: transformed by several reversible stages and compared against a target in .rodata 3. The binaries are not fully identical across rounds: .rodata base moves the middle table-driven stages are data-dependent the final bytewise stage is code-generated per binary So the solve path is: reverse the client protocol reverse the binary format and inversion logic make the last stage dynamic instead of hardcoding one sample submit answers until

## Concept

This is a remote reversing challenge. The attachment gives you a client, but the real task is to solve a sequence of challenge binaries served by the remote instance and submit the exact 64-byte input each binary expects. The challenge has three important parts: 1. The provided client speaks a small custom binary protocol to the server and receives one ELF per round. 2. Each ELF validates a 64-byte input: first 4 bytes: SHA-256 preimage check last 60 bytes: transformed by several reversible stages and compared against a target in .rodata 3. The binaries are not fully identical across rounds: .rodata base moves the middle table-driven stages are data-dependent the final bytewise stage is code-generated per binary So the solve path is: reverse the client protocol reverse the binary format and inversion logic make the last stage dynamic instead of hardcoding one sample submit answers until

## Objective

Reproduce the documented solution for rev/oldschool and recover the flag.

## Prerequisites

- Install: pip install pyelftools capstone unicorn

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Final Solve
- Final Solve (command 2)
- Final Solve (command 3)

## Tools

python, gdb, file, hashcat

## Phases

### exploitation: Final Solve

This is the working end-to-end solve script: Run it with: Notes: This script expects hashcat and gdb to be installed and usable locally. Python dependencies are pyelftools, capstone, and unicorn.

```python
#!/usr/bin/env python3
import socket
import struct
import subprocess
import tempfile
from pathlib import Path

from capstone import CS_ARCH_X86, CS_MODE_64, Cs
from capstone.x86_const import X86_OP_MEM, X86_REG_RIP
from elftools.elf.elffile import ELFFile
from unicorn import UC_ARCH_X86, UC_MODE_64, Uc
from unicorn.x86_const import (
    UC_X86_REG_R10,
    UC_X86_REG_R11,
    UC_X86_REG_R12,
    UC_X86_REG_R13,
    UC_X86_REG_R14,
    UC_X86_REG_R15,
    UC_X86_REG_R8,
    UC_X86_REG_R9,
    UC_X86_REG_RAX,
    UC_X86_REG_RBP,
    UC_X86_REG_RBX,
    UC_X86_REG_RCX,
    UC_X86_REG_RDI,
    UC_X86_REG_RDX,
    UC_X86_REG_RFLAGS,
    UC_X86_REG_RIP,
    UC_X86_REG_RSI,
    UC_X86_REG_RSP,
)

HOST = "{target_ip}"
PORT = 8080

MSG_CHALLENGE_REQUEST = 1
MSG_CHALLENGE_RESPONSE = 2
MSG_ANSWER_REQUEST = 3
MSG_ANSWER_RESPONSE = 4

HASHCAT_MASK = "?b?b?b?b"

def rol8(x: int, n: int) -> int:
    n &= 7
    if n == 0:
        return x & 0xFF
    return ((x > (8 - n))) & 0xFF

def ror8(x: int, n: int) -> int:
    n &= 7
    if n == 0:
        return x & 0xFF
    return ((x >> n) | (x  bytes:
    data = bytearray()
    while len(data)  tuple[int, bytes]:
    header = recv_exact(sock, 5)
    msg_type = header[0]
    size = struct.unpack(">I", header[1:])[0]
    return msg_type, recv_exact(sock, size)

def write_frame(sock: socket.socket, msg_type: int, payload: bytes) -> None:
    sock.sendall(bytes([msg_type]) + struct.pack(">I", len(payload)) + payload)

def read_varint(buf: bytes, pos: int) -> tuple[int, int]:
    value = 0
    shift = 0
    while True:
        b = buf[pos]
        pos += 1
        value |= (b & 0x7F)  bytes:
    out = bytearray()
    while True:
        b = value & 0x7F
        value >>= 7
        if value:
            out.append(b | 0x80)
        else:
            out.append(b)
            return bytes(out)

def parse_challenge_response(payload: bytes) -> dict:
    out = {"binary_data": b"", "binary_hash": b"", "prob_index": 0, "prob_total": 0}
    pos = 0
    while pos > 3
        wire = key & 7
        if wire == 2:
            size, pos = read_varint(payload, pos)
            data = payload[pos : pos + size]
            pos += size
            if field == 1:
                out["binary_data"] = data
            elif field == 2:
                out["binary_hash"] = data
        elif wire == 0:
            value, pos = read_varint(payload, pos)
            if field == 3:
                out["prob_index"] = value
            elif field == 4:
                out["prob_total"] = value
        else:
            raise ValueError(f"unsupported wire type: {wire}")
    return out

def parse_answer_response(payload: bytes) -> dict:
    out = {"correct": False, "has_next": False, "flag": b""}
    pos = 0
    while pos > 3
        wire = key & 7
        if wire == 0:
            value, pos = read_varint(payload, pos)
            if field == 1:
                out["correct"] = bool(value)
            elif field == 2:
                out["has_next"] = bool(value)
        elif wire == 2:
            size, pos = read_varint(payload, pos)
            data = payload[pos : pos + size]
            pos += size
            if field == 3:
                out["flag"] = data
        else:
            raise ValueError(f"unsupported wire type: {wire}")
    return out

def build_answer_request(binary_hash: bytes, answer: bytes) -> bytes:
    out = bytearray()
    out.extend(write_varint((1 << 3) | 2))
    out.extend(write_varint(len(binary_hash)))
    out.extend(binary_hash)
    out.extend(write_varint((2 << 3) | 2))
    out.extend(write_varint(len(answer)))
    out.extend(answer)
    return bytes(out)

class BinarySolver:
    DIGEST_OFF = 0x20
    PROGRAM_OFF = 0x40
    TARGET_OFF = 0x60
    OP1_OFF = 0x1A0
    OP2_OFF = 0x2A0
    OP3_OFF = 0x480
    OP4_OFF = 0xC80
    STACK_BASE = 0x70000000
    STACK_SIZE = 0x20000

    def __init__(self, path: Path):
        self.path = path
        with path.open("rb") as f:
            elf = ELFFile(f)
            text = elf.get_section_by_name(".text")
            ro = elf.get_section_by_name(".rodata")
            self.text_addr = text["sh_addr"]
            self.text = text.data()
            self.rodata_addr = ro["sh_addr"]
            self.rodata = ro.data()
        self.text_insns = self.disassemble_text()
        self.final_break_off = self.find_final_break_off()
        self.final_loop_start, self.final_loop_end =
```

### exploitation: Final Solve (command 2)

This is the working end-to-end solve script: Run it with: Notes: This script expects hashcat and gdb to be installed and usable locally. Python dependencies are pyelftools, capstone, and unicorn.

```bash
python ./solve.py
```

### exploitation: Final Solve (command 3)

This is the working end-to-end solve script: Run it with: Notes: This script expects hashcat and gdb to be installed and usable locally. Python dependencies are pyelftools, capstone, and unicorn.

```bash
pip install pyelftools capstone unicorn
```

## Source

- Repository: `CloudTronUSA/codegate2026-writeups`
- Path: `rev/oldschool.md`
- Commit: `03a808133c21b217d4b56d02616ff70ae5d966ab`
- URL: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/rev/oldschool.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
