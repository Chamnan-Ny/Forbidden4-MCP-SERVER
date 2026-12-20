# experimental sat solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F708C57490F083C`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: crypto/Reduce, Reuse, Recycle/output/support/experimental_sat_solver.py
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Reduce,%20Reuse,%20Recycle/output/support/experimental_sat_solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

Solver for BlackHat MEA Qualification CTF 2026 - Reduce, Reuse, Recycle.

## Concept

Solver for BlackHat MEA Qualification CTF 2026 - Reduce, Reuse, Recycle.

## Objective

Use the documented experimental sat solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- experimental sat solver
- crypto
- Python

## Tools

python, file, pycryptodome, z3

## Phases

### analysis: Review the documented script

Solver for BlackHat MEA Qualification CTF 2026 - Reduce, Reuse, Recycle.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: experimental sat solver

Run the documented experimental sat solver script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Solver for BlackHat MEA Qualification CTF 2026 - Reduce, Reuse, Recycle."""

from __future__ import annotations

import argparse
import itertools
import json
import os
import re
import socket
import sys
import time
from pathlib import Path

from Crypto.Cipher import AES
from pycryptosat import Solver as CryptoSolver
from pysat.solvers import Solver as PySatSolver

HOST = "tcp.flagyard.com"
PORT = 32205
FLAG_RE = re.compile(rb"BHFlagY\{[^}\r\n]+\}")
R = 0xE1000000000000000000000000000000
FIELD_ONE = 1  int:
    z = 0
    v = y
    for i in range(128):
        if x & (1 > 1) ^ (R if v & 1 else 0)
    return z

def gf_pow(x: int, exponent: int) -> int:
    result = FIELD_ONE
    while exponent:
        if exponent & 1:
            result = gf_mul(result, x)
        x = gf_mul(x, x)
        exponent >>= 1
    return result

def ghash_blocks(blocks: list[bytes], h: int) -> int:
    y = 0
    for block in blocks:
        if len(block) != 16:
            raise ValueError("GHASH blocks must be 16 bytes")
        y = gf_mul(y ^ int.from_bytes(block, "big"), h)
    return y

def padded_blocks(data: bytes) -> list[bytes]:
    padded = data + bytes((-len(data)) % 16)
    return [padded[i : i + 16] for i in range(0, len(padded), 16)]

def ghash_ciphertext_shape(data: bytes, h: int) -> int:
    length_block = (len(data) * 8).to_bytes(16, "big")
    return ghash_blocks(padded_blocks(data) + [length_block], h)

def project_high_nibbles(value: int) -> int:
    projected = 0
    for byte in value.to_bytes(16, "big"):
        projected = (projected > 4)
    return projected

def high_nibble_text(tag: bytes) -> str:
    return "".join(f"{byte >> 4:x}" for byte in tag)

def low_nibble_text(tag: bytes) -> str:
    return "".join(f"{byte & 0xF:x}" for byte in tag)

def combine_nibbles(high: str, low: str) -> bytes:
    if len(high) != 16 or len(low) != 16:
        raise ValueError("expected 16 high and low tag nibbles")
    return bytes((int(a, 16)  tuple[int, list[int]]:
    """Return one x with columns*x=target and a basis for the kernel."""
    basis: dict[int, tuple[int, int]] = {}
    kernel: list[int] = []
    for index, original in enumerate(columns):
        value = original
        combination = 1  int:
    ref = PROBE_CHARS[0].encode()
    if any(len(PROBE_CHARS[i].encode()) != 1 for i in (0, 1, 2)):
        raise AssertionError("first three probes must be one-byte UTF-8")
    deltas = []
    observations = []
    for index in (1, 2):
        raw = PROBE_CHARS[index].encode()
        block = bytes([ref[0] ^ raw[0]]) + bytes(15)
        deltas.append(int.from_bytes(block, "big"))
        observations.append(int(high_tags[0], 16) ^ int(high_tags[index], 16))

    columns = []
    for bit in range(128):
        v = 1  x^4 is bijective. Its inverse is x -> x^(2^126).
    h = gf_pow(h4, 1 > bit) & 1, set()) for bit in range(8)]

def xor_byte(left, right):
    return [(a ^ b, variables_a ^ variables_b) for (a, variables_a), (b, variables_b) in zip(left, right)]

def symbolic_plaintext(prefix: bytes, key_hex):
    return [constant_byte(value) for value in prefix + FIXED] + list(key_hex)

def tag_difference_equations(short_prefix: bytes, long_prefix: bytes, key_hex, tail_stream, h: int):
    short = symbolic_plaintext(short_prefix, key_hex)
    long = symbolic_plaintext(long_prefix, key_hex)
    if len(long) != len(short) + 1:
        raise ValueError("the alignment pair must differ by exactly one byte")

    difference = [xor_byte(short[i], long[i]) for i in range(len(short))]
    difference.append(xor_byte(long[-1], tail_stream))
    difference.extend([constant_byte(0)] * ((-len(difference)) % 16))
    block_count = len(difference) // 16
    length_delta = (len(short) * 8) ^ (len(long) * 8)
    constant = gf_mul(length_delta, h)
    equations = [set() for _ in range(128)]

    for position, byte in enumerate(difference):
        block_index = position // 16
        h_power = gf_pow(h, block_count + 1 - block_index)
        byte_offset = position % 16
        for bit in range(8):
            bit_block = (1  None:
    constant, equations = linear_form
    for index in range(16):
        for nibble_bit in range(4):
            output_bit = 124 - 8 * index + nibble_bit
            observed_bit = (observed >> (4 * (15 - index) + nibble_bit)) & 1
            wanted = observed_bit ^ ((constant >> output_bit) & 1)
            variables = sorted(equations[output_bit])
            if not variables:
                if wanted:
                    circuit.solver.add_clause([])
                continue
            value = circuit.xor(*variables) if len(variables) > 1 else variables[0]
            circuit.solver.add_clause([value if wanted else -value])

class SatCircuit:
    def __init__(self, solver, first_free_variable: int, native_xor: bool = True):
        self.solver = solver
        self.next_variable = first_free_variable
        self.native_xor = native_xor

    def new_variable(self) -> int:
        result = self.next_variable
        self.next_variable += 1
        return result

    def xor(self, *variables: int, constant: bool = False) -> int:
        if not variables:
            raise ValueError("xor gate needs at least one input")
        if self.native_xor and hasattr(self.solver, "add_xor_clause"):
            output = self.new_variable()
            self.solver.add_xor_clause([*variables, output], constant)
            return output

        def xor2(left: int, right: int) -> int:
            output = self.new_variable()
            self.solver.add_clause([-left, -right, -output])
            self.solver.add_clause([left, right, -output])
            self.solver.add_clause([left, -right, output])
            self.solver.add_clause([-left, right, output])
            return output

        current = variables[0]
        for variable in variables[1:]:
            current = xor2(current, variable)
        output = self.new_variable()
        if constant:
            self.solver.add_clause([current, output])
            self.solver.add_clause([-current, -output])
        else:
            self.solver.add_clause([-current, output])
            self.solver.add_clause([current, -output])
        return output

    def and_(self, left: int, right: int) -> int:
        output = self.new_variable()
        self.solver.add_clause([-left, -right, output])
        self.solver.add_clause([left, -output])
        self.solver.add_clause([right, -output])
        return output

    def sbox(self, q):
        """Boyar-Peralta bitsliced AES S-box; q is little-endian by bit."""
        x0, x1, x2, x3, x4, x5, x6, x7 = q[7], q[6], q[5], q[4], q[3], q[2], q[1], q[0]
        y14 = self.xor(x3, x5)
        y13 = self.xor(x0, x6)
        y9 = self.xor(x0, x3)
        y8 = self.xor(x0, x5)
        t0 = self.xor(x1, x2)
        y1 = self.xor(t0, x7)
        y4 = self.xor(y1, x3)
        y12 = self.xor(y13, y14)
        y2 = self.xor(y1, x0)
        y5 = self.xor(y1, x6)
        y3 = self.xor(y5, y8)
        t1 = self.xor(x4, y12)
        y15 = self.xor(t1, x5)
        y20 = self.xor(t1, x1)
        y6 = self.xor(y15, x7)
        y10 = self.xor(y15, t0)
        y11 = self.xor(y20, y9)
        y7 = self.xor(x7, y11)
        y17 = self.xor(y10, y11)
        y19 = self.xor(y10, y8)
        y16 = self.xor(t0, y11)
        y21 = self.xor(y13, y16)
        y18 = self.xor(x0, y16)

        t2 = self.and_(y12, y15)
        t3 = self.and_(y3, y6)
        t4 = self.xor(t3, t2)
        t5 = self.and_(y4, x7)
        t6 = self.xor(t5, t2)
        t7 = self.and_(y13, y16)
        t8 = self.and_(y5, y1)
        t9 = self.xor(t8, t7)
        t10 = self.and_(y2, y7)
        t11 = self.xor(t10, t7)
        t12 = self.and_(y9, y11)
        t13 = self.and_(y14, y17)
        t14 = self.xor(t13, t12)
        t15 = self.and_(y8, y10)
        t16 = self.xor(t15, t12)
        t17 = self.xor(t4, t14)
        t18 = self.xor(t6, t16)
        t19 = self.xor(t9, t14)
        t20 = self.xor(t11, t16)
        t21 = self.xor(t17, y20)
        t22 = self.xor(t18, y19)
        t23 = self.xor(t19, y21)
        t24 = self.xor(t20, y18)

        t25 = self.xor(t21, t22)
        t26 = self.and_(t21, t23)
        t27 = self.xor(t24, t26)
        t28 = self.and_(t25, t27)
        t29 = self.xor(t28, t22)
        t30 = self.xor(t23, t24)
        t31 = self.xor(t22, t26)
        t32 = self.and_(t31, t30)
        t33 = self.xor(t32, t24)
        t34 = self.xor(t23, t33)
        t35 = self.xor(t27, t33)
        t36 = self.and_(t24, t35)
        t37 = self.xor(t36, t34)
        t38 = self.xor(t27, t36)
        t39 = self.and_(t29, t38)
        t40 = self.xor(t25, t39)

        t41 = self.xor(t40, t37)
        t42 = self.xor(t29, t33)
        t43 = self.xor(t29, t40)
        t44 = self.xor(t33, t37)
        t45 = self.xor(t42, t41)
        z0 = self.and_(t44, y15)
        z1 = self.and_(t37, y6)
        z2 = self.and_(t33, x7)
        z3 = self.and_(t43, y16)
        z4 = self.and_(t40, y1)
        z5 = self.and_(t29, y7)
        z6 = self.and_(t42, y11)
        z7 = self.and_(t45, y17)
        z8 = self.and_(t41, y10)
        z9 = self.and_(t44, y12)
        z10 = self.and_(t37, y3)
        z11 = self.and_(t33, y4)
        z12 = self.and_(t43, y13)
        z13 = self.and_(t40, y5)
        z14 = self.and_(t29, y2)
        z15 = self.and_(t42, y9)
        z16 = self.and_(t45, y14)
        z17 = self.and_(t41, y8)

        t46 = self.xor(z15, z16)
        t47 = self.xor(z10, z11)
        t48 = self.xor(z5, z13)
        t49 = self.xor(z9, z10)
        t50 = self.xor(z2, z12)
        t51 = self.xor(z2, z5)
        t52 = self.xor(z7, z8)
        t53 = self.xor(z0, z3)
        t54 = self.xor(z6, z7)
        t55 = self.xor(z16, z17)
        t56 = self.xor(z12, t48)
        t57 = self.xor(t50, t53)
        t58 = self.xor(z4, t46)
        t59 = self.xor(z3, t54)
        t60 = self.xor(t46, t57)
        t61 = self.xor(z14, t57)
        t62 = self.xor(t52, t58)
        t63 = self.xor(t49, t58)
        t64 = self.xor(z4, t59)
        t65 = self.xor(t61, t62)
        t66 = self.xor(z1, t63)
        s0 = self.xor(t59, t63)
        s6 = self.xor(t56, t62, constant=True)
        s7 = self.xor(t48, t60, constant=True)
        t67 = self.xor(t64, t65)
        s3 = self.xor(t53, t66)
        s4 = self.xor(t51, t66)
        s5 = self.xor(t47, t65)
        s1 = self.xor(t64, s3, constant=True)
        s2 = self.xor(t55, t67, constant=True)
        return [s7, s6, s5, s4, s3, s2, s1, s0]

class XorDimacsRecorder:
    def __init__(self):
        self.clauses: list[list[int]] = []
        self.xors: list[tuple[list[int], bool]] = []
        self.max_variable = 0

    def add_clause(self, clause) -> None:
        clause = list(clause)
        self.clauses.append(clause)
        if clause:
            self.max_variable = max(self.max_variable, max(abs(value) for value in clause))

    def add_xor_clause(self, variables, rhs) -> None:
        variables = list(variables)
        if not variables:
            if rhs:
                self.add_clause([])
            return
        self.xors.append((variables, bool(rhs)))
        self.max_variable = max(self.max_variable, max(variables))

    def write(self, path: Path) -> None:
        lines = [f"p cnf {self.max_variable} {len(self.clauses) + len(self.xors)}"]
        lines.extend(" ".join(map(str, clause)) + " 0" for clause in self.clauses)
        for variables, rhs in self.xors:
            literals = variables if rhs else [-variables[0], *variables[1:]]
            lines.append("x" + " ".join(map(str, literals)) + " 0")
        path.write_text("\n".join(lines) + "\n", encoding="ascii")

def circuit_xor_byte(circuit: SatCircuit, left, right, constant: int = 0):
    return [
        circuit.xor(left[bit], right[bit], constant=bool(constant & (1  tuple[bytes, int]:
    dump_path = os.environ.get("RRR_DUMP_XCNF")
    solver = XorDimacsRecorder() if dump_path else CryptoSolver(threads=1)
    circuit = SatCircuit(solver, 513)

    # Variables 1..512 are 32 groups of 16 one-hot nibble choices. This makes
    # both the lowercase ASCII representation and the raw AES key bits native
    # XORs, while the only nonlinear constraint is exactly-one per group.
    hex_vars = []
    for index in range(32):
        choices = list(range(1 + 16 * index, 17 + 16 * index))
        solver.add_clause(choices)
        for left in range(16):
            for right in range(left + 1, 16):
                solver.add_clause([-choices[left], -choices[right]])
        byte = []
        for bit in range(8):
            variables = {
                choices[nibble]
                for nibble in range(16)
                if ord(f"{nibble:x}") & (1  tuple[bytes, bytes, int]:
    plaintexts = [ch.encode() + FIXED + key.hex().encode() for ch in PROBE_CHARS]
    representatives = [0, 3, 4, 5]  # UTF-8 lengths 1, 2, 3, 4
    lengths = [len(plaintexts[index]) for index in representatives]
    if lengths != [47, 48, 49, 50]:
        raise AssertionError(f"unexpected representative lengths: {lengths}")

    observations = []
    for index in representatives:
        observations.append(int.from_bytes(full_tags[index], "big") ^ ghash_ciphertext_shape(plaintexts[index], h))
    target = 0
    for value in observations:
        target = (target = length:
                    outputs.append(0)
                    continue
                stream = bytearray(length)
                stream[position] = 1  24:
        raise ValueError(f"unexpectedly large stage-1 nullspace: {len(kernel)}")

    aes = AES.new(key, AES.MODE_ECB)
    tested = 0
    for selector in range(1 > (128 + 8 * position)) & 0xFF for position in range(50))
        j0 = aes.decrypt(s)
        prefix = j0[:12]
        counter = int.from_bytes(j0[12:], "big")
        expected_stream = b"".join(
            aes.encrypt(prefix + ((counter + step) & 0xFFFFFFFF).to_bytes(4, "big"))
            for step in range(1, 5)
        )[:50]
        if stream != expected_stream:
            continue

        h2 = gf_mul(h, h)
        nonce_length_block = (128).to_bytes(16, "big")
        numerator = int.from_bytes(j0, "big") ^ gf_mul(int.from_bytes(nonce_length_block, "big"), h)
        nonce_int = gf_mul(numerator, gf_pow(h2, (1  bytes:
        data = bytearray()
        while marker not in data:
            chunk = self.socket.recv(4096)
            if not chunk:
                raise EOFError(f"connection closed before {marker!r}; got {bytes(data)!r}")
            data.extend(chunk)
        self.transcript.extend(data)
        return bytes(data)

    def send_line(self, data: bytes) -> None:
        self.file.write(data + b"\n")

    def close(self) -> None:
        self.file.close()
        self.socket.close()

def parse_tag_lines(data: bytes, prompt: bytes) -> list[str]:
    if not data.endswith(prompt):
        raise ValueError(f"missing prompt {prompt!r}")
    body = data[: -len(prompt)]
    lines = [line.decode("ascii") for line in body.splitlines() if line]
    if len(lines) != 6 or any(not re.fullmatch(r"[0-9a-f]{16}", line) for line in lines):
        raise ValueError(f"unexpected tag response: {data!r}")
    return lines

def run_remote(host: str, port: int, evidence_path: Path | None) -> bytes:
    remote = Remote(host, port)
    evidence: dict[str, object] = {
        "endpoint": f"{host}:{port}",
        "probe_codepoints": [f"U+{ord(ch):04X}" for ch in PROBE_CHARS],
        "probe_utf8": PROBE.encode().hex(),
    }
    try:
        remote.read_until(b"> ")
        remote.send_line(PROBE.encode())
        high_tags = parse_tag_lines(remote.read_until(b"keys[0]> "), b"keys[0]> ")
        print("[+] received stage-0 upper tag nibbles", flush=True)

        h = recover_h(high_tags)
        print(f"[+] recovered GHASH H = {h:032x}", flush=True)
        key, key_candidates = recover_key(high_tags, h, progress=True)
        print(f"[+] recovered key[0] after {key_candidates} candidates", flush=True)
        remote.send_line(key.hex().encode())

        remote.read_until(b"> ")
        remote.send_line(PROBE.encode())
        low_tags = parse_tag_lines(remote.read_until(b"keys[1]> "), b"keys[1]> ")
        full_tags = [combine_nibbles(high, low) for high, low in zip(high_tags, low_tags)]
        j0, nonce, nonce_candidates = recover_counter_and_nonce(key, h, full_tags)
        print(f"[+] recovered J0 = {j0.hex()}", flush=True)
        print(f"[+] recovered key[1] after {nonce_candidates} candidates", flush=True)
        remote.send_line(nonce.hex().encode())

        tail = remote.read_until(b"}")
        match = FLAG_RE.search(tail)
        if not match:
            raise ValueError(f"flag not found in final response: {tail!r}")
        flag = match.group(0)
        print(flag.decode(), flush=True)

        evidence.update(
            {
                "high_tags": high_tags,
                "low_tags": low_tags,
                "full_tags": [tag.hex() for tag in full_tags],
                "ghash_h": f"{h:032x}",
                "key_candidates_tested": key_candidates,
                "nonce_candidates_tested": nonce_candidates,
                "j0": j0.hex(),
                "flag": flag.decode(),
            }
        )
        if evidence_path is not None:
            evidence_path.parent.mkdir(parents=True, exist_ok=True)
            evidence_path.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
        return flag
    finally:
        remote.close()

def simulate() -> tuple[list[str], list[str], bytes, bytes]:
    key = bytes.fromhex("00112233445566778899001122334455")
    nonce = bytes.fromhex("ffeeddccbbaa99887766554433221100")
    high_tags = []
    low_tags = []
    for ch in PROBE_CHARS:
        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
        cipher.encrypt(ch.encode() + FIXED + key.hex().encode())
        tag = cipher.digest()
        high_tags.append(high_nibble_text(tag))
        low_tags.append(low_nibble_text(tag))
    return high_tags, low_tags, key, nonce

def self_test() -> None:
    high_tags, low_tags, expected_key, expected_nonce = simulate()
    h = recover_h(high_tags)
    expected_h = int.from_bytes(AES.new(expected_key, AES.MODE_ECB).encrypt(ZERO_BLOCK), "big")
    if h != expected_h:
        raise AssertionError(f"H mismatch: {h:032x} != {expected_h:032x}")
    key, key_candidates = recover_key(high_tags, h, progress=True)
    if key != expected_key:
        raise AssertionError(f"key mismatch: {key.hex()} != {expected_key.hex()}")
    full_tags = [combine_nibbles(high, low) for high, low in zip(high_tags, low_tags)]
    _, nonce, nonce_candidates = recover_counter_and_nonce(key, h, full_tags)
    if nonce != expected_nonce:
        raise AssertionError(f"nonce mismatch: {nonce.hex()} != {expected_nonce.hex()}")
    print(f"self-test passed (key models={key_candidates}, nonce vectors={nonce_candidates})")

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default=HOST)
    parser.add_argument("--port", type=int, default=PORT)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--evidence", type=Path)
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
        else:
            run_remote(args.host, args.port, args.evidence)
        return 0
    except Exception as exc:
        print(f"[-] {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `crypto/Reduce, Reuse, Recycle/output/support/experimental_sat_solver.py`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Reduce,%20Reuse,%20Recycle/output/support/experimental_sat_solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
