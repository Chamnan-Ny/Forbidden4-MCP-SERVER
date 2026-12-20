# positive thinking

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0EC63861098AC08A`
> Repository: TechDudie/uiuctf2026
> Original path: positive-thinking/solve.py
> Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/positive-thinking/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Uiuctf 2026
**Difficulty:** 

## Description

!/usr/bin/env python3 Must be smaller than ROOT - PREV_ROOT ~= 0.1493

## Concept

!/usr/bin/env python3 Must be smaller than ROOT - PREV_ROOT ~= 0.1493

## Objective

Use the documented positive thinking script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- positive thinking
- miscellaneous
- Python

## Tools

python, pwntools

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 Must be smaller than ROOT - PREV_ROOT ~= 0.1493

**Expected:** The script's inputs and assumptions match the target.

### exploitation: positive thinking

Run the documented positive thinking script with challenge-specific values.

```python
#!/usr/bin/env python3
import base64
import math
import tenseal as ts
from pwn import remote, context

context.log_level = "info"

HOST = "positive-thinking.chal.uiuc.tf"
PORT = 1337

DEN = 2**49
MAX_SECRET = 2**50 - 1

ROOT = math.cos(math.pi / 16)          # largest positive root of T8
PREV_ROOT = math.cos(3 * math.pi / 16) # previous positive-side root

# Must be smaller than ROOT - PREV_ROOT ~= 0.1493
SWING = 0.14

r = remote(HOST, PORT, ssl=True, sni=HOST)
print("connected")

r.recvuntil(b"Public context:\n")
ctx_b64 = r.recvline().strip()
ctx = ts.context_from(base64.b64decode(ctx_b64))

r.recvuntil(b"Encrypted value:\n")
enc_b64 = r.recvline().strip()
enc_secret = ts.ckks_vector_from(ctx, base64.b64decode(enc_b64))

lo, hi = 0, MAX_SECRET

for q in range(100):
    print(f"iter {q}: range=[{lo}, {hi}]")
    mid = (lo + hi) // 2

    # Scale so every possible secret in [lo, hi] maps into the safe interval
    # around ROOT, without crossing the previous Chebyshev root.
    half_width = max(mid - lo, hi - mid, 1)
    alpha = SWING * DEN / half_width

    # plaintext becomes:
    #   DEN * ROOT + alpha * (secret - mid)
    probe = (enc_secret - float(mid)) * alpha
    probe = probe + (ROOT * DEN)

    payload = base64.b64encode(probe.serialize())

    print("a")
    r.recvuntil(b"Serialized ciphertext:")
    r.recvuntil(b"> ")
    print("b")
    r.sendline(payload)

    print("c")
    line = r.recvline().decode(errors="ignore").strip()
    print("d:", line)
    while line not in ("Positive", "Not positive"):
        line = r.recvline().decode(errors="ignore").strip()
    print("e")

    is_positive = line == "Positive"

    # Guess mid every time. If secret == mid, we win immediately.
    r.recvuntil(b"Secret: ")
    print("f")
    r.sendline(str(mid).encode())
    print("g")

    response = r.recvline(timeout=2)
    print("h")
    if response and b"<REDACTED_FLAG>" in response:
        print(response.decode().strip())
        break

    if is_positive:
        lo = mid + 1
    else:
        hi = mid - 1

    print(f"[{q+1:02d}] {line:12s} mid={mid} range=[{lo}, {hi}]")
else:
    print("Failed. Final range:", lo, hi)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TechDudie/uiuctf2026`
- Path: `positive-thinking/solve.py`
- Commit: `af34dbc732bb0be0c27423b05f05b39b716808c6`
- URL: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/positive-thinking/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
