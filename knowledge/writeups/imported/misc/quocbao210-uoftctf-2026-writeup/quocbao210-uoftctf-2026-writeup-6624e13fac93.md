# Guess The Number — Write up (189 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B6EEFDCF88CCB3A`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Misc/Guess The Number/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Misc/Guess%20The%20Number/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** UofTCTF
**Difficulty:** 

## Description

The server picks a secret random number x (up to ~100 bits) and then: 1. Lets you ask 50 yes/no questions about x, by submitting an “expression”. 2. After 50 questions, you must guess x exactly to get the flag. Normally, a yes/no question only gives 1 bit of information. Since x is ~100 bits, you’d expect to need around 100 yes/no questions (e.g., binary search with x < mid) to recover it. The challenge only gives 50, so it looks impossible. The “hidden trick” is that the server leaks extra information through timing (how long it takes to answer), so we can effectively get 2 bits per query instead of 1.

## Concept

Look at how and/or are implemented: In Python, and/or short-circuit: A and B: if A is false, Python never evaluates B. A or B: if A is true, Python never evaluates B. So if we put something very expensive (slow) in B, then: When the condition is met, the server becomes slow. Otherwise, it stays fast. Even though the server only prints Yes!/No!, the response time leaks another bit.

## Objective

Reproduce the documented solution for Guess The Number — Write up (189 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The bug/vulnerability: timing side-channel via short-circuiting
- Bit 1 (timing)
- Full exploit script (Python)
- Full exploit script (Python) (command 2)

## Tools

netcat, python

## Phases

### analysis: The bug/vulnerability: timing side-channel via short-circuiting

Look at how and/or are implemented: In Python, and/or short-circuit: A and B: if A is false, Python never evaluates B. A or B: if A is true, Python never evaluates B. So if we put something very expensive (slow) in B, then: When the condition is met, the server becomes slow. Otherwise, it stays fast. Even though the server only prints Yes!/No!, the response time leaks another bit.

```py
case "and":
    return evaluate(arg1, x) and evaluate(arg2, x)
case "or":
    return evaluate(arg1, x) or evaluate(arg2, x)
```

### analysis: Bit 1 (timing)

b1 = (v >= 2) That’s a boolean. We want to trigger an expensive computation only if b1 is true. We use this trick: (v >= 2) and ((2HEAVY_EXP) and 0) Why it works: If (v >= 2) is false, the and short-circuits: the expensive part is skipped → fast. If (v >= 2) is true, it must evaluate ((2HEAVY_EXP) and 0): 2HEAVY_EXP is a huge nonzero integer → truthy truthy and 0 returns 0 This forces the big exponentiation to actually run, costing time. Crucially, this timing-leak term always evaluates to somet

Documented artifact:
expr = (v % 2) + ((v >= 2) and ((2**HEAVY_EXP) and 0))

**Expected:** returns 0 This forces the big exponentiation to actually run, costing time.

### exploitation: Full exploit script (Python)

Save as solve.py locally (or just run it as-is): Run it:

```py
#!/usr/bin/env python3
import socket
import time

HOST = "{target_ip}"
PORT = 5000

# Chosen so the heavy path is clearly slower, but still finishes within time/memory.
HEAVY_EXP = 25_000_000

class Tube:
    def __init__(self, sock: socket.socket):
        self.s = sock
        self.buf = b""

    def _recv(self, n=4096) -> bytes:
        data = self.s.recv(n)
        if not data:
            raise EOFError
        return data

    def recvuntil(self, token: <REDACTED_SECRET>, timeout=60) -> bytes:
        self.s.settimeout(timeout)
        while token not in self.buf:
            self.buf += self._recv(4096)
        idx = self.buf.index(token) + len(token)
        out = self.buf[:idx]
        self.buf = self.buf[idx:]
        return out

    def recvline(self, timeout=60) -> bytes:
        return self.recvuntil(b"\n", timeout=timeout)

    def sendline(self, s: str) -> None:
        self.s.sendall(s.encode() + b"\n")

def build_expr(bitpair_index: int) -> dict:
    shift = 2 * bitpair_index

    # v = (x // 2**shift) % 4
    v = {
        "op": "%",
        "arg1": {
            "op": "/",
            "arg1": "x",
            "arg2": 2**shift,
        },
        "arg2": 4,
    }

    # b0 = v % 2
    b0 = {"op": "%", "arg1": v, "arg2": 2}

    # b1 = (v >= 2)
    b1 = {"op": ">=", "arg1": v, "arg2": 2}

    heavy = {"op": "**", "arg1": 2, "arg2": HEAVY_EXP}

    # Force 'heavy' to be evaluated only when b1 is true,
    # but return a falsy value (0) so it doesn't change the final boolean.
    heavy_and_0 = {"op": "and", "arg1": heavy, "arg2": 0}
    timing_term = {"op": "and", "arg1": b1, "arg2": heavy_and_0}

    # expr = b0 + timing_term
    return {"op": "+", "arg1": b0, "arg2": timing_term}

def threshold_largest_gap(durations):
    s = sorted(durations)
    best_gap = -1.0
    best_mid = None
    for a, b in zip(s, s[1:]):
        gap = b - a
        if gap > best_gap:
            best_gap = gap
            best_mid = (a + b) / 2
    return best_mid

def main():
    sock = socket.create_connection((HOST, PORT), timeout=5)
    t = Tube(sock)

    lsb_bits = [0] * 50
    durations = [0.0] * 50

    for i in range(50):
        t.recvuntil(b": ", timeout=60)  # "Input your expression (...): "
        expr = build_expr(i)

        start = time.perf_counter()
        t.sendline(repr(expr))
        line = t.recvline(timeout=300).decode(errors="replace").strip()
        dt = time.perf_counter() - start

        lsb_bits[i] = 1 if line == "Yes!" else 0
        durations[i] = dt

    thr = threshold_largest_gap(durations)

    bits = [0] * 100
    for i in range(50):
        bits[2 * i] = lsb_bits[i]
        bits[2 * i + 1] = 1 if durations[i] > thr else 0

    x = 0
    for k, b in enumerate(bits):
        x |= (b << k)

    t.recvuntil(b": ", timeout=60)  # "Guess the number: "
    t.sendline(str(x))

    out = b""
    sock.settimeout(2)
    try:
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            out += chunk
    except Exception:
        pass

    print(out.decode(errors="replace"))

if __name__ == "__main__":
    main()
```

### exploitation: Full exploit script (Python) (command 2)

Save as solve.py locally (or just run it as-is): Run it:

```bash
python3 solve.py
```

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Misc/Guess The Number/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Misc/Guess%20The%20Number/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
