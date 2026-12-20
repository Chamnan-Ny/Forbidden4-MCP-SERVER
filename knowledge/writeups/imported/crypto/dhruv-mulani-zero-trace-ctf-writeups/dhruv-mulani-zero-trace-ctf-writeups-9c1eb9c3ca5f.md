# Token Forge — HackCTF Crypto Challenge Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A75116D8932BC91E`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Token_Forge_Writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Token_Forge_Writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Target: request_ids.log + tokengen.py + admin_reset.sealed Category: Crypto Vulnerability: Truncated-LCG state recovery — only the low 32 bits are hidden, so the full 64-bit state (and therefore the seal key) is predictable Flag: <REDACTED_FLAG> Status: Solved Date: 2026-10-25

## Concept

Reproduce the documented solution for Token Forge — HackCTF Crypto Challenge Write-up and recover the flag.

## Objective

Reproduce the documented solution for Token Forge — HackCTF Crypto Challenge Write-up and recover the flag.

## Prerequisites

- GCC is the only non-stdlib dependency. If it is unavailable, solve.py --python runs the same search in pure Python.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/3 snippets parsed; none executed.

## Indicators

- 1. Executive Summary
- 1. Executive Summary (command 2)
- 4. Phase 0 — File Enumeration
- 5.1 The leaked generator

## Tools

python, strings, file

## Phases

### analysis: 1. Executive Summary

An edge gateway uses a 64-bit Linear Congruential Generator (LCG) as its internal "sequence generator". The same generator hands out two very different things: 1. Public request-ids, which are the generator's state with the low LOW_BITS = 32 bits chopped off (token(s) = s >> 32). 2. The admin password-reset token, which is sealed with a key derived from the *next full 64-bit state* (SHA256(b"reqid-seal-" + str(next_state))). The challenge ships ten consecutive request-ids, the generator source,

Documented artifact:
state0 = 0x32a38bf3a9e9bae3
  ...
state10 = 0xb7bb30593513439e      (last logged id = 0xb7bb3059)
state11 = 0x426a53911d4bc615      ← the state used to seal the reset token
        = <REDACTED_SECRET>

**Expected:** outputs are consecutive, the only unknown is the low 32 bits of the first state.

### analysis: 1. Executive Summary (command 2)

An edge gateway uses a 64-bit Linear Congruential Generator (LCG) as its internal "sequence generator". The same generator hands out two very different things: 1. Public request-ids, which are the generator's state with the low LOW_BITS = 32 bits chopped off (token(s) = s >> 32). 2. The admin password-reset token, which is sealed with a key derived from the *next full 64-bit state* (SHA256(b"reqid-seal-" + str(next_state))). The challenge ships ten consecutive request-ids, the generator source,

Documented artifact:
top 32 bits of 10 consecutive states (known)
        ↓
brute-force low 32 bits of s₁  (2³², ~2 s in C)
        ↓
verify s₂…s₁₀ against the log  →  unique state0
        ↓
advance to s₁₁ = next state
        ↓
key = SHA256(b"reqid-seal-" + str(s₁₁))
        ↓
ks  = SHA256(key + counter_be32), XOR ciphertext
        ↓
read admin_reset_token, skip preview_token
        ↓
<REDACTED_FLAG>

**Expected:** outputs are consecutive, the only unknown is the low 32 bits of the first state.

### enumeration: 4. Phase 0 — File Enumeration

Observations: 1. Three small files. The whole challenge fits in memory and can be read completely, line by line. 2. tokengen.py is ~634 bytes. The generator is simple enough to verify by hand. 3. request_ids.log is 301 bytes. Ten 13-character lines plus comments — ten outputs. 4. admin_reset.sealed is 576 bytes, mostly a single hex ciphertext line. No README and no key file. Everything needed must be derivable from these three artifacts.

```bash
ls -la /home/boss/Works/ctf/Zero_trace/Token_Forge
total 12
drwxr-xr-x 1 boss boss  88 Oct 25 18:48 .
drwxr-xr-x 1 boss boss 334 Oct 25 18:47 ..
-rw-r--r-- 1 boss boss 576 Oct 25 18:47 admin_reset.sealed
-rw-r--r-- 1 boss boss 301 Oct 25 18:48 request_ids.log
-rw-r--r-- 1 boss boss 634 Oct 25 18:48 tokengen.py
```

**Expected:** outputs.

### analysis: 5.1 The leaked generator

Perform the documented 5.1 The leaked generator step.

```python
#!/usr/bin/env python3
"""edge-gateway internal sequence generator  (leaked from a core dump).

The gateway mints request-ids and the admin password-reset token from the
same sequence generator. `request_ids.log` holds consecutive ids (the
HIGH bits of successive states). `admin_reset.sealed` was sealed with the
NEXT state after the last logged id.
"""

A = 6364136223846793005
C = 1442695040888963407
MASK = (1  int:
    return (A * s + C) & MASK

def token(s: int) -> int:
    """Public id = top (64-LOW_BITS) bits of the state; low bits discarded."""
    return s >> LOW_BITS
```

### analysis: 5.3 The critical observation

A truncated LCG with a known recurrence is not safe just because part of the state is hidden. Writing the state as the recurrence splits cleanly: So one unknown 32-bit value, l₁, determines the entire chain. Each additional logged id is an independent 32-bit check on that value. With nine checks, false positives are astronomically unlikely: the expected number of survivors after nine filters is 2³² / (2³²)⁹, i.e. one in 2²⁵⁶ — in practice either exactly one solution or none. This is the whole ch

Documented artifact:
sᵢ = (tᵢ << 32) | lᵢ        where tᵢ = token(sᵢ),  lᵢ ∈ [0, 2³²)

### analysis: 5.3 The critical observation (command 2)

A truncated LCG with a known recurrence is not safe just because part of the state is hidden. Writing the state as the recurrence splits cleanly: So one unknown 32-bit value, l₁, determines the entire chain. Each additional logged id is an independent 32-bit check on that value. With nine checks, false positives are astronomically unlikely: the expected number of survivors after nine filters is 2³² / (2³²)⁹, i.e. one in 2²⁵⁶ — in practice either exactly one solution or none. This is the whole ch

Documented artifact:
lᵢ₊₁ = (A·lᵢ + C) mod 2³²                                  (low half, independent)
tᵢ₊₁ = (A·tᵢ + carry(lᵢ)) mod 2³²                          (high half, depends on lᵢ)

### analysis: 5.4 The request-id log

Ten ids, oldest first, consecutive. The ordering matters only for the initial brute-force state; the chain check works in either direction once you know it.

**Expected:** # edge-gateway request-id log  (newest requests get a fresh id)
# ids are emitted by the service's internal sequence generator
# one id per line, oldest first:

req-032a38bf3
req-0b67f750a
req-0b658d79a
req-00c1f3bf4
req-0d4b95a26
req-0a4bd019e
req-0f0759990
req-0fd8be8bf
req-0e3b17eea
req-0b7bb3059

### analysis: 5.5 The sealed blob

The seal is a hand-rolled SHA-256 counter-mode stream cipher. It is not the hard part. The key is SHA256("reqid-seal-" + str(next_state)), and the format is explicit: decimal str() of an integer, big-endian 32-bit counter starting at 0. Two details that will bite later: str(next_state) is decimal, not hex. The counter is big-endian (counter_be32).

**Expected:** # admin password-reset payload, sealed with the NEXT request-id's FULL state
# key  = SHA256(b'reqid-seal-' + str(next_state).encode())
# ks   = SHA256(key + counter_be32), counter from 0; payload = ct XOR ks
ciphertext_hex: 1d4f9c59...5774b9aec

### analysis: 7.1 F1 — The request-id format looks like 36 bits, not 32

The first thing that stands out is the width of the ids: token(s) = s >> 32 returns a value < 2³², which is at most 8 hex digits. Yet every id has 9 hex characters. At first glance 0x032a38bf3 is a 36-bit-looking number, which contradicts the source. Resolution: the leading 0 is numerically a no-op. int("032a38bf3", 16) is exactly 0x32a38bf3. The ids are 8-hex-digit 32-bit values printed with zero-padding to 9 characters (consistent with a %09x-style format, or a fixed "0" prefix). Confirming wi

**Expected:** req-032a38bf3      ← 9 hex characters
req-0b67f750a
req-0b658d79a
...
...
parsed:     0x32a38bf3 0xb67f750a 0xb658d79a 0x0c1f3bf4 ...
bit lengths:    30         32         32         28      ...

### analysis: 7.2 F2 — Pure Python is workable but ~270× slower than C

The natural first implementation is Python. A micro-benchmark of the inner loop: So Python *would* finish, but ~9 minutes is long for a search that has a known, trivial C implementation. The approach was changed to C with -O2: Change: move the 2³² loop to C. Keep Python for parsing and decryption, where performance is irrelevant. This is a real approach change, not a theoretical one: the first instinct (script it in Python) was measured and replaced. Lesson: measure before committing to a langua

**Expected:** python: 4,194,304 steps in 0.525 s = 7,989,298 steps/s
extrapolated 2^32 full scan: 0.15 hours (~9 minutes), single core
...
$ gcc -O2 -o solve solve.c && time ./solve
MATCH lo=2850667235 state0=0x32a38bf3a9e9bae3 next=0x426a53911d4bc615
total matches: 1
real  0m2.0s

### analysis: 7.3 F3 — Naive verification multiplies the cost by 9

The obvious candidate loop checks all nine following ids for every low-bit guess: Worst case that is 2³² × 9 ≈ 3.9 × 10¹⁰ state advances. The fix is standard early exit: check the very next state first and break on mismatch. Under a random model, only ~1 candidate in 2³² survives the first check, so the amortized cost collapses to ~2³² single-step checks plus a negligible tail. Change: order the checks so the cheapest discriminator runs first and break immediately. This is why the run is ~2 s an

```python
for lo in range(2**32):
    s = (t[0] > 32) != t[i]:
            fail
```

### analysis: 7.3 F3 — Naive verification multiplies the cost by 9 (command 2)

The obvious candidate loop checks all nine following ids for every low-bit guess: Worst case that is 2³² × 9 ≈ 3.9 × 10¹⁰ state advances. The fix is standard early exit: check the very next state first and break on mismatch. Under a random model, only ~1 candidate in 2³² survives the first check, so the amortized cost collapses to ~2³² single-step checks plus a negligible tail. Change: order the checks so the cheapest discriminator runs first and break immediately. This is why the run is ~2 s an

```c
for (uint64_t lo = 0; lo > 32) != t[i]) { ok = 0; break; }   // early exit
    }
    ...
}
```

## Lessons Learned

- "Truncated output" ≠ "hidden state." For a known LCG, hiding 32 of 64 bits leaves a 2³² search — trivial.
- The effective security is the hidden entropy, not the state size.
- Never share a state stream between public and secret values.
- This is the root of the whole challenge.
- Consecutive outputs are the enabler.
- A single truncated output is ambiguous by 2³²; ten consecutive ones pin the state uniquely.

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Token_Forge_Writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Token_Forge_Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
