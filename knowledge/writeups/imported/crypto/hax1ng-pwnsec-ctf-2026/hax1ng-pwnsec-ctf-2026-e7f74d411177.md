# Hashbrown

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E9C8514AB923ACA`
> Repository: hax1ng/pwnsec-ctf-2026
> Original path: crypto/hashbrown/README.md
> Source: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/crypto/hashbrown/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

I mixed two hash recipes and let them share one secret seasoning. One side gives you a small menu of faulty SHA-256 executions. The other side will not reveal hashes directly, except for one digest that must be unlocked. Recover enough of the session state and submit a 1024-byte payload that matches the target. @Curiosity We're given the service source (main.py plus the hash implementations sha256.py, sha256_faults.py, xxh3_custom.py) and a live TCP service.

## Concept

Reproduce the documented solution for Hashbrown and recover the flag.

## Objective

Reproduce the documented solution for Hashbrown and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/3 snippets parsed; none executed.

## Indicators

- Initial Analysis
- 1. Two SHA faults expose both ends of an 8-round bridge
- 3. The XXH3 finalizer is algebraically invertible — so forge the accumulator
- Exploitation

## Tools

python, pwntools

## Phases

### analysis: Initial Analysis

The service (main.py) has a four-option menu and holds two secrets per session: The menu: FaultSHA — returns faulty_sha256_digest(sha_key, name). A "fault" literally flips one bit in the SHA-256 Python source before exec-ing it (sha256_faults.py). IIHashEqualBatch — takes up to 4096 pairs of 257-byte messages and returns, per pair, a single bit: do the two custom-XXH3 digests match? It never reveals a digest. UnlockDigest — once, given the token sha256(b"unlock:" + sha_key), reveals the XXH3 dig

```python
sha_key = KNOWN_24_BYTE_PREFIX || RANDOM_31_BYTE_SUFFIX   # exactly 55 bytes
seed    = random 64-bit integer
```

**Expected:** returns faulty_sha256_digest(sha_key, name).

### analysis: 1. Two SHA faults expose both ends of an 8-round bridge

The key is 55 bytes — the largest message that still fits one padded 64-byte SHA block, so there's no carried-over state to worry about. Two faults are enough: r24 turns for t in range(64) into range(24): SHA stops after round 23, so the digest (minus the fixed feed-forward) is state24. thr35 turns if t <= 15 into if t <= 35. SHA then reads schedule words W[16..35] from past the end of the block; Python returns empty slices → int() → 0. Every later schedule word only depends on this zeroed regio

**Expected:** W[t] = sigma1(W[t-2]) + W[t-7] + sigma0(W[t-15]) + W[t-16]   (mod 2^32)

### analysis: 3. The XXH3 finalizer is algebraically invertible — so forge the accumulator

GetFlag wants a real 1024-byte preimage, not just the recovered state. The merge finalizer per 64-bit half is: All reversible (right-xor-shift undoes MSB-first; the odd multiplier is invertible mod 2^64). Inverting both halves and subtracting the length constants leaves two target sums of fold64(a,b) = low64(a*b) XOR high64(a*b) terms. By choosing the target accumulator cleverly (zeroing one fold argument via C XOR C = 0), the 128-bit target splits into two independent 64-bit equations fold64(c0

```python
x ^= x >> 37;  x *= 0x165667919E3779F9;  x ^= x >> 32
```

### exploitation: Exploitation

Full exploit: solve.py (end-to-end). Challenge source for reference: main.py, sha256.py, sha256_faults.py, xxh3_custom.py. solve.py has a local self-test mode that spawns main.py with deterministic secrets: The Python side needs pwntools and numpy; the two fold claw searches were offloaded to a CUDA host. Successful run:

```bash
python3.13 -u solve.py                       # local self-test
python3.13 -u solve.py --remote --host CHALLENGE_HOST   # live
```

**Expected:** [*] requesting r24 and thr35 SHA faults
[+] SHA key = 5b0de77c5ad3bef9...70b370fd4bfc0e
[+] unlocked zero digest = 2e29646b41adbb8f300054ab22b96979
[+] seed low32 = 4155ec1c (45195 equality pairs)
[+] seed high32 = fd5cc213 (53987 total equality pairs)
[+] full seed = fd5cc2134155ec1c
[*] solving two fold claws and realizing target accumulator
[+] forged 1024-byte payload
[+] flag:

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- A "fault" that flips a source bit before exec can expose intermediate SHA state; two well-chosen faults bracket an 8-round bridge whose injected words are then uniquely solvable — no brute force.
- A single padded SHA block (<=55 bytes) means no unknown carried state — pick message lengths accordingly.
- An equality-only oracle is still powerful: balancing a custom hash's +x terms turns it into a carry/borrow-class oracle, recoverable 32 bits at a time with a tiny carry automaton instead of 2^32 guesses.
- Invertible finalizers (right-xor-shift + odd multiply mod 2^n) mean "recover the state" can become "forge a real preimage." Zeroing fold arguments via k XOR k = 0 splits a 128-bit target into independent 64-bit claw searches.
- Distinguished-point claw search gives birthday-bound (~2^32) work for a 64-bit equation without a 2^32-entry table.

## Source

- Repository: `hax1ng/pwnsec-ctf-2026`
- Path: `crypto/hashbrown/README.md`
- Commit: `e318d219c0b701ff6bdc9200d79ac90f264a12c7`
- URL: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/crypto/hashbrown/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
