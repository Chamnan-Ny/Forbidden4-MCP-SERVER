# solve2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-008C002606A86317`
> Repository: TechDudie/uiuctf2026
> Original path: positive-thinking/solve2.py
> Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/positive-thinking/solve2.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Uiuctf 2026
**Difficulty:** 

## Description

!/usr/bin/env python3 Roots of T8(x), sorted increasing. T8 is positive on these x-intervals.

## Concept

!/usr/bin/env python3 Roots of T8(x), sorted increasing. T8 is positive on these x-intervals.

## Objective

Use the documented solve2 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve2
- miscellaneous
- Python
- solve3
- solve4

## Tools

python, pwntools

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 Roots of T8(x), sorted increasing. T8 is positive on these x-intervals.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve2

Run the documented solve2 script with challenge-specific values.

```python
#!/usr/bin/env python3
import base64
import math
from pwn import remote, context
import tenseal as ts

context.log_level = "info"

HOST = "positive-thinking.chal.uiuc.tf"
PORT = 1337

DEN = 2**49
MAX_SECRET = 2**50 - 1
MAX_QUERIES = 100

# Roots of T8(x), sorted increasing.
ROOTS = sorted(math.cos((2*k + 1) * math.pi / 16) for k in range(8))

# T8 is positive on these x-intervals.
POS_X = [
    (-float("inf"), ROOTS[0]),
    (ROOTS[1], ROOTS[2]),
    (ROOTS[3], ROOTS[4]),
    (ROOTS[5], ROOTS[6]),
    (ROOTS[7], float("inf")),
]

def merge(intervals):
    intervals = sorted(intervals)
    out = []

    for lo, hi in intervals:
        lo = max(0, lo)
        hi = min(MAX_SECRET, hi)

        if lo > hi:
            continue

        if out and lo  cur:
                out.append((cur, b[k][0] - 1))

            cur = max(cur, b[k][1] + 1)

            if cur > hi:
                break

            k += 1

        if cur  0.
    """
    out = []

    for lo_x, hi_x in POS_X:
        if lo_x == -float("inf"):
            lo = 0
        else:
            lo = math.floor(lo_x * DEN - bias) + 1

        if hi_x == float("inf"):
            hi = MAX_SECRET
        else:
            hi = math.ceil(hi_x * DEN - bias) - 1

        out.append((lo, hi))

    return merge(out)

def filter_candidates(candidates, bias, is_positive):
    pos = positive_intervals_for_bias(bias)

    if is_positive:
        return intersect(candidates, pos)

    return subtract(candidates, pos)

def kth_candidate(candidates, k):
    for lo, hi in candidates:
        n = hi - lo + 1
        if k  ")
        r.sendline(payload)

        sign = recv_status(r)

        r.recvuntil(b"Secret: ")
        r.sendline(str(guess).encode())

        response = r.recvline(timeout=5)

        if response and b"<REDACTED_FLAG>" in response:
            print(response.decode(errors="ignore").strip())
            raise SystemExit

        return sign

    candidates = [(0, MAX_SECRET)]

    for q in range(MAX_QUERIES):
        remaining = MAX_QUERIES - q
        total = count(candidates)

        print(f"[{q:02d}] candidates={total}, intervals={len(candidates)}")

        # If the candidate set is small enough, just spend the remaining guesses.
        if total <= remaining:
            dummy = fresh_secret()

            for guess in all_candidates(candidates):
                submit_probe(dummy, guess)

            raise RuntimeError("exhausted small candidate set without flag")

        bias = choose_best_bias(candidates)

        # Add-only probe: no ciphertext multiplication, so no level-depth damage.
        probe = fresh_secret() + float(bias)

        # Guess a plausible candidate each round. Sometimes this wins early.
        guess = kth_candidate(candidates, total // 2)

        is_positive = submit_probe(probe, guess)
        candidates = filter_candidates(candidates, bias, is_positive)

        if not candidates:
            raise RuntimeError("candidate set became empty, probably a boundary/noise issue")

    raise RuntimeError(f"used all queries, remaining candidates: {candidates[:20]}")

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: solve3

Run the documented solve3 script with challenge-specific values.

```python
#!/usr/bin/env python3
import base64
import math
from pwn import remote, context
import tenseal as ts

context.log_level = "info"

HOST = "positive-thinking.chal.uiuc.tf"
PORT = 1337

DEN = 2**49
MAX_SECRET = 2**50 - 1
MAX_QUERIES = 100

SIGN_SLACK = 16

# Roots of T8(x), sorted increasing.
ROOTS = sorted(math.cos((2*k + 1) * math.pi / 16) for k in range(8))

# T8 is positive on these x-intervals.
POS_X = [
    (-float("inf"), ROOTS[0]),
    (ROOTS[1], ROOTS[2]),
    (ROOTS[3], ROOTS[4]),
    (ROOTS[5], ROOTS[6]),
    (ROOTS[7], float("inf")),
]

def root_ambiguity_intervals_for_bias(bias, slack=SIGN_SLACK):
    """
    Values very close to a Chebyshev root are numerically dangerous under CKKS.
    Keep them regardless of whether the server said Positive or Not positive.
    """
    out = []

    for root in ROOTS:
        center = int(round(root * DEN - bias))
        out.append((center - slack, center + slack))

    return merge(out)

def merge(intervals):
    intervals = sorted(intervals)
    out = []

    for lo, hi in intervals:
        lo = max(0, lo)
        hi = min(MAX_SECRET, hi)

        if lo > hi:
            continue

        if out and lo  cur:
                out.append((cur, b[k][0] - 1))

            cur = max(cur, b[k][1] + 1)

            if cur > hi:
                break

            k += 1

        if cur  0.
    """
    out = []

    for lo_x, hi_x in POS_X:
        if lo_x == -float("inf"):
            lo = 0
        else:
            lo = math.floor(lo_x * DEN - bias) + 1

        if hi_x == float("inf"):
            hi = MAX_SECRET
        else:
            hi = math.ceil(hi_x * DEN - bias) - 1

        out.append((lo, hi))

    return merge(out)

def filter_candidates(candidates, bias, is_positive):
    pos = positive_intervals_for_bias(bias)
    ambiguous = root_ambiguity_intervals_for_bias(bias)

    if is_positive:
        keep = merge(pos + ambiguous)
    else:
        neg = subtract([(0, MAX_SECRET)], pos)
        keep = merge(neg + ambiguous)

    return intersect(candidates, keep)

def final_guess_order(candidates, budget):
    """
    Guess exact candidates first, then spend leftover guesses just outside
    the candidate interval(s), where CKKS sign error is most likely to have
    displaced the true secret.
    """
    guesses = []
    seen = set()

    def add(x):
        if 0 = budget:
                return guesses

    # Then expand outward from interval boundaries.
    d = 1
    while len(guesses) = budget:
                return guesses

        d += 1

        if not made_progress and d > budget + 1000:
            break

    return guesses

def kth_candidate(candidates, k):
    for lo, hi in candidates:
        n = hi - lo + 1
        if k  ")
        r.sendline(payload)

        sign = recv_status(r)

        r.recvuntil(b"Secret: ")
        r.sendline(str(guess).encode())

        while True:
            response = r.recvline(timeout=1)

            if not response:
                break

            if b"<REDACTED_FLAG>" in response:
                print(response.decode(errors="ignore").strip())
                raise SystemExit

            if b"Keep trying!" in response:
                break

        return sign

    candidates = [(0, MAX_SECRET)]

    for q in range(MAX_QUERIES):
        remaining = MAX_QUERIES - q
        total = count(candidates)

        print(f"[{q:02d}] candidates={total}, intervals={len(candidates)}")

        # If the candidate set is small enough, just spend the remaining guesses.
        if total <= remaining:
            dummy = fresh_secret()
            guesses = final_guess_order(candidates, remaining)

            print(f"[final] trying {len(guesses)} guesses around {candidates}")

            for guess in guesses:
                submit_probe(dummy, guess)

            raise RuntimeError(f"exhausted final guess window without flag: {candidates}")

        bias = choose_best_bias(candidates)

        # Add-only probe: no ciphertext multiplication, so no level-depth damage.
        probe = fresh_secret() + float(bias)

        # Guess a plausible candidate each round. Sometimes this wins early.
        guess = kth_candidate(candidates, total // 2)

        is_positive = submit_probe(probe, guess)
        candidates = filter_candidates(candidates, bias, is_positive)

        if not candidates:
            raise RuntimeError("candidate set became empty, probably a boundary/noise issue")

    raise RuntimeError(f"used all queries, remaining candidates: {candidates[:20]}")

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: solve4

Run the documented solve4 script with challenge-specific values.

```python
#!/usr/bin/env python3
import base64
import math
from pwn import remote, context
import tenseal as ts

context.log_level = "info"

HOST = "positive-thinking.chal.uiuc.tf"
PORT = 1337

DEN = 2**49
MAX_SECRET = 2**50 - 1
MAX_QUERIES = 100

SIGN_SLACK = 2**30
FINAL_RADIUS = 2**32

# Roots of T8(x), sorted increasing.
ROOTS = sorted(math.cos((2*k + 1) * math.pi / 16) for k in range(8))

# T8 is positive on these x-intervals.
POS_X = [
    (-float("inf"), ROOTS[0]),
    (ROOTS[1], ROOTS[2]),
    (ROOTS[3], ROOTS[4]),
    (ROOTS[5], ROOTS[6]),
    (ROOTS[7], float("inf")),
]

def root_ambiguity_intervals_for_bias(bias, slack=SIGN_SLACK):
    out = []

    for root in ROOTS:
        center = int(round(root * DEN - bias))
        out.append((center - slack, center + slack))

    return merge(out)

def filter_candidates(candidates, bias, is_positive):
    pos = positive_intervals_for_bias(bias)
    ambiguous = root_ambiguity_intervals_for_bias(bias)

    if is_positive:
        keep = merge(pos + ambiguous)
    else:
        neg = subtract([(0, MAX_SECRET)], pos)
        keep = merge(neg + ambiguous)

    return intersect(candidates, keep)

def merge(intervals):
    intervals = sorted(intervals)
    out = []

    for lo, hi in intervals:
        lo = max(0, lo)
        hi = min(MAX_SECRET, hi)

        if lo > hi:
            continue

        if out and lo  cur:
                out.append((cur, b[k][0] - 1))

            cur = max(cur, b[k][1] + 1)

            if cur > hi:
                break

            k += 1

        if cur  0.
    """
    out = []

    for lo_x, hi_x in POS_X:
        if lo_x == -float("inf"):
            lo = 0
        else:
            lo = math.floor(lo_x * DEN - bias) + 1

        if hi_x == float("inf"):
            hi = MAX_SECRET
        else:
            hi = math.ceil(hi_x * DEN - bias) - 1

        out.append((lo, hi))

    return merge(out)

def final_guess_order(candidates, budget):
    guesses = []
    seen = set()

    def add(x):
        if 0 = budget:
                return guesses
        d += 1

    return guesses

def kth_candidate(candidates, k):
    for lo, hi in candidates:
        n = hi - lo + 1
        if k  mid gives Positive.
    root = ROOTS[-1]
    return round(root * DEN - mid)

def choose_best_bias(candidates):
    total = count(candidates)
    best_bias = None
    best_score = total + 1

    for bias in candidate_biases(candidates):
        pos_count = count(intersect(candidates, positive_intervals_for_bias(bias)))

        if pos_count == 0 or pos_count == total:
            continue

        score = max(pos_count, total - pos_count)

        if score  ")
        r.sendline(payload)

        sign = recv_status(r)

        r.recvuntil(b"Secret: ")
        r.sendline(str(guess).encode())

        while True:
            response = r.recvline(timeout=1)

            if not response:
                break

            if b"<REDACTED_FLAG>" in response:
                print(response.decode(errors="ignore").strip())
                raise SystemExit

            if b"Keep trying!" in response:
                break

        return sign

    candidates = [(0, MAX_SECRET)]

    for q in range(MAX_QUERIES):
        remaining = MAX_QUERIES - q
        total = count(candidates)

        print(f"[{q:02d}] candidates={total}, intervals={len(candidates)}")

        # If the candidate set is small enough, just spend the remaining guesses.
        if total <= min(remaining, 24):
            dummy = fresh_secret()
            guesses = final_guess_order(candidates, remaining)

            print(f"[final] trying {len(guesses)} guesses around {candidates}")

            for guess in guesses:
                submit_probe(dummy, guess)

            raise RuntimeError(f"exhausted final guess window without flag: {candidates}")

        if len(candidates) == 1:
            bias = choose_midpoint_bias(candidates)
        else:
            bias = choose_best_bias(candidates)

        # Add-only probe: no ciphertext multiplication, so no level-depth damage.
        probe = fresh_secret() + float(bias)

        # Guess a plausible candidate each round. Sometimes this wins early.
        guess = kth_candidate(candidates, total // 2)

        is_positive = submit_probe(probe, guess)
        candidates = filter_candidates(candidates, bias, is_positive)

        if not candidates:
            raise RuntimeError("candidate set became empty, probably a boundary/noise issue")

    raise RuntimeError(f"used all queries, remaining candidates: {candidates[:20]}")

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TechDudie/uiuctf2026`
- Path: `positive-thinking/solve2.py`
- Commit: `af34dbc732bb0be0c27423b05f05b39b716808c6`
- URL: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/positive-thinking/solve2.py
- Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/positive-thinking/solve3.py
- Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/positive-thinking/solve4.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
