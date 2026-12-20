# iihash

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-791D05E4E1357595`
> Repository: hax1ng/Sekai-CTF-2026
> Original path: crypto/iihash/README.md
> Source: https://github.com/hax1ng/Sekai-CTF-2026/blob/d9eb9564e1d098e3a45fd91d3ca91440300b73c6/crypto/iihash/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** Sekai CTF 2026
**Difficulty:** 

## Description

The official challenge text was not recorded during the competition. The challenge ships a single file, challenge.py, a nc-style interactive service. On each connection it generates a random 64-bit seed and exposes a keyed xxhash.xxh3_128 oracle: Two operations, both requiring inputs strictly longer than 256 bytes: 1. Hash — return xxh3_128(data, seed) for attacker-chosen data. 2. Get Flag — succeeds only if the raw 16-byte digest equals b"Give me the flag" (bytes <REDACTED_HASH>). The seed is fresh per connection and never revealed. A signal.alarm(600) bounds the session. The goal is to submit an input whose keyed XXH3-128 digest is *exactly* the 16 target bytes.

## Concept

Reproduce the documented solution for iihash and recover the flag.

## Objective

Reproduce the documented solution for iihash and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Vulnerability / Core Concept
- Stage 1 — leak `seed_low32` (Python, against the oracle)
- Stage 2 — brute the high 32 bits (C, [`recover_high.c`](recover_high.c))

## Tools

netcat, python, file

## Phases

### analysis: Initial Analysis

XXH3 is a non-cryptographic hash. There is no off-the-shelf attack to look up, and naively hitting one specific 128-bit output under an unknown 64-bit key is not brute-forceable. So the attack must come from the hash's internal arithmetic. Two facts shape everything: The > 256 length gate forces the XXH3 long-input path. We never touch the short-input logic, which simplifies the model considerably. The oracle is queryable many times under one fixed seed before we submit. That is exactly what a d

**Expected:** data_key       = data_word ^ secret_word
acc[lane ^ 1] += data_word                       # linear raw-sum term
acc[lane]     += low32(data_key) * high32(data_key)   # the nonlinear product term
...
secret_even_word = default_secret_word + seed   (mod 2^64)
secret_odd_word  = default_secret_word - seed   (mod 2^64)

### analysis: Vulnerability / Core Concept

The exploitable structure is the product term: If either 32-bit half is zero, the whole product is zero. This "multiply-by-zero" collapse is the lever for the entire attack, and it shows up twice: 1. Chosen collisions to leak the seed. Because low32(data_word ^ secret_word) = 0 whenever low32(data_word) = low32(secret_word), we can null out a word's product contribution *if we guess the secret's low 32 bits*. The seed enters the secret linearly, so guessing low32(secret) is equivalent to guessin

**Expected:** low32(data_word ^ secret_word) * high32(data_word ^ secret_word)

### analysis: Stage 1 — leak `seed_low32` (Python, against the oracle)

build_pairs() enumerates lane / stripe pairs sharing a seed sign, precomputing the known constant c = secret2_low - secret1_low (mod 2^32). make_pred_payloads emits the differential pair (delta moved between the two words of a lane), and each collision is turned into direct bit constraints on seed_low32 via eq_mask / solve_candidates: Newly surfaced candidates are batch-verified with the exact zero-product collision (make_exact_low_payloads). A successful remote run:

```python
def make_pred_payloads(p, g, r):
    H = 1 << r
    g2 = (g + p.c) & MASK32
    a = bytearray(p.length); b = bytearray(p.length)
    idx1 = p.s1*8 + p.lane; idx2 = p.s2*8 + p.lane
    put64(a, idx1, (0 << 32) | g);  put64(a, idx2, (H << 32) | g2)
    put64(b, idx1, (H << 32) | g);  put64(b, idx2, (0 << 32) | g2)
    return bytes(a), bytes(b)
```

**Expected:** [+] seed_low = f69325ac after 81504 tests / 163008 hashes

### exploitation: Stage 2 — brute the high 32 bits (C, [`recover_high.c`](recover_high.c))

One hash of a fixed 320-byte all-zero message pins the seed. recover_high inverts the avalanche on that digest and tries all 2^32 high-halves, checking which seed = high32<<32 | seed_low32 reproduces the observed pre-avalanche state:

```c
for (uint64_t h = 0; h < (1ULL<<32); h++) {
    uint64_t seed = (h<<32) | slow;
    pre320_zero(seed, &pl, &ph);
    if (pl == targetL && ph == targetH) { /* found high32 */ }
}
```

**Expected:** [*] zero320 digest 480274c7d6e50497ea12159a19c2ed23
[+] seed = 84cf28fbf69325ac

### exploitation: Stage 3 — meet-in-the-middle on the merge (C, [`final_solver.c`](final_solver.c))

For a 1024-byte payload the long path processes 15 normal stripes plus one final stripe with no accumulator scrambling — a clean, fully modelled state. The target digest is avalanche-inverted to two pre-merge 64-bit values. Choosing accumulators so each low-half merge pair reduces to fold64(1 * Y_i) = Y_i linearizes the low merge to Y0 + Y1 + Y2 + Y3 = target_low_premerge, leaving only the high merge nonlinear in four variables. That is solved by MITM: hash all (Y0, Y1) with Y0 + Y1 = A into a t

**Expected:** Y 000000002193732d 275ead3a52602bd5 000000006741846b 2191c5b45b547a8a
sums 48f072ef36899df7/cb69b5b4abde0ca6
digest 47697665206d652074686520666c6167

### analysis: Orchestration and keepalive

solve_iihash.py chains all four stages (recover_seed_low → recover_high_on_compute → final_payload_on_compute → submit). The 2^32 brute and the MITM are compiled C run on a multi-core (SSH alias, redacted). Because the MITM can take a minute or two and the service has an idle timeout under its signal.alarm(600), the driver fires harmless hash queries as keepalives while the solver runs. Run it with:

```bash
./solve_iihash.py --remote --tries-per-r 96 --max-pairs 180
```

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** <REDACTED_FLAG>
...
[+] seed_low = f69325ac after 81504 tests / 163008 hashes
[+] seed = 84cf28fbf69325ac
...
digest 47697665206d652074686520666c6167
[+] got payload len=1024
[+] Target verified. <REDACTED_FLAG>

## Lessons Learned

- XXH3 is a fast hash, not a MAC. The attack never brute-forces a 128-bit output; it
- Find where nonlinearity vanishes before reaching for a solver. The low32*high32
- Linearity in the key is a gift. Because the seed enters the secret additively,
- Invertible finalizers cut the problem in half. The XXH3 avalanche is a bijection, so
- Build a bit-exact reference model and diff it against the real library first. In a
- Read the flag / title for the intended method. "LLL in differential cryptanalysis"

## Source

- Repository: `hax1ng/Sekai-CTF-2026`
- Path: `crypto/iihash/README.md`
- Commit: `d9eb9564e1d098e3a45fd91d3ca91440300b73c6`
- URL: https://github.com/hax1ng/Sekai-CTF-2026/blob/d9eb9564e1d098e3a45fd91d3ca91440300b73c6/crypto/iihash/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
