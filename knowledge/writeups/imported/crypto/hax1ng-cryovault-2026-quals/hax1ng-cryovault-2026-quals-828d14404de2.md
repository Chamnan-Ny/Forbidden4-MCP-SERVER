# brine

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D8C0651792FE1D4`
> Repository: hax1ng/Cryovault-2026-Quals
> Original path: crypto/brine/README.md
> Source: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/crypto/brine/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

A Kestrel CT-9 sounding head holds the brine loop's calibration profile in a sealed table, and the vault's recovery bundle was sealed against it: open the bundle. Send {"cmd":"SESSION"} first for a head of your own, and start with README.md. nc 0.cloud.chals.io 12312 We get a line-delimited JSON service over TCP and an attachment (brine.zip) containing a README, a local simulator (brine_sim.py), and the firmware 2.4.1 source drop under challenge/. The extracted source is included here under challenge/. The device stores a sorted table of 32 secret 32-bit setpoints (sigma_1 .. sigma_32). That table never leaves the device. The recovery bundle we must open is AES-256-GCM encrypted under a key derived directly from the table: So SHA-256 and AES-GCM are not the target. The job is to recover the 32 inputs to SHA-256.

## Concept

Reproduce the documented solution for brine and recover the flag.

## Objective

Reproduce the documented solution for brine and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- Vulnerability / Core Concept
- Vulnerability / Core Concept (command 2)
- Exploitation
- Exploitation (command 2)

## Tools

netcat, python

## Phases

### analysis: Vulnerability / Core Concept

The whole attack rests on a timing side channel in the table lookup, visible in challenge/src/ct9_sounder.py. The head keeps a "finger" (a bookmark) at the rank of the last lookup. A new lookup galops from the finger to the new rank, and the number of gallop steps depends on how far the finger has to move: The returned deltas are synthesized as BASE_NS + CAV_DELTA_NS * cav + jitter, where each active gallop step gets an independent chance to add a "cavitation event" (+12000 ns). More gallop step

```python
def rank(profile, w):      # number of setpoints <= w
    ...
def gallop_steps(finger, target_rank):
    d = abs(target_rank - finger)
    return 1 if d == 0 else 1 + floor(log2(d))
```

**Expected:** returned deltas are synthesized as BASE_NS + CAV_DELTA_NS * cav + jitter, where each active gallop step gets an independent chance to add a "cavitation event" (+12000 ns).

### analysis: Vulnerability / Core Concept (command 2)

The whole attack rests on a timing side channel in the table lookup, visible in challenge/src/ct9_sounder.py. The head keeps a "finger" (a bookmark) at the rank of the last lookup. A new lookup galops from the finger to the new rank, and the number of gallop steps depends on how far the finger has to move: The returned deltas are synthesized as BASE_NS + CAV_DELTA_NS * cav + jitter, where each active gallop step gets an independent chance to add a "cavitation event" (+12000 ns). More gallop step

```python
BASE_NS, CAV_DELTA_NS = 48000, 12000
def cavitation_score(deltas):
    return sum((d - BASE_NS) // CAV_DELTA_NS for d in deltas) / len(deltas)
```

**Expected:** returned deltas are synthesized as BASE_NS + CAV_DELTA_NS * cav + jitter, where each active gallop step gets an independent chance to add a "cavitation event" (+12000 ns).

### exploitation: Exploitation

1. Recover setpoints from the side channel. Starting from a known anchor rank k, ranks k and k+1 fall in the low class and sigma_(k+2) is the first non-low point — so we binary-search that transition, then walk the odd and even subsequences across the whole table. The driver is solve_brine.py (the per-session RESUME token is redacted). Its core: Each candidate boundary is re-checked at x-1, x, (x+1) under a stable anchor before being accepted. 2. Brute the one stubborn entry against the GCM tag.

```python
def is_low(self, anchor_w, test_w):
    self.sound(anchor_w, 1)                 # set the finger
    ds = self.sound(test_w, TEST_REPS)      # 2048 samples
    mean = sum((d - BASE_NS)//CAV_DELTA_NS for d in ds) / TEST_REPS
    return mean < LOW_CUTOFF

# first transition = sigma_1; then walk odd/even subsequences:
sigma[k+2] = boundary(sigma[k], U32_MAX,
                      lambda w, a=sigma[k]: not is_low(a, w), True)
```

**Expected:** Output (plaintext.

### exploitation: Exploitation (command 2)

1. Recover setpoints from the side channel. Starting from a known anchor rank k, ranks k and k+1 fall in the low class and sigma_(k+2) is the first non-low point — so we binary-search that transition, then walk the odd and even subsequences across the whole table. The driver is solve_brine.py (the per-session RESUME token is redacted). Its core: Each candidate boundary is re-checked at x-1, x, (x+1) under a stable anchor before being accepted. 2. Brute the one stubborn entry against the GCM tag.

```python
for candidate in range(1, 2**32 - 1):
    profile = sorted(known31 + [candidate])
    key = sha256(b"BRINE-SEAL-v2" + b"".join(x.to_bytes(4,"big") for x in profile)).digest()
    if valid_gcm_tag(key, nonce, ciphertext, wanted_tag):
        break
```

**Expected:** Output (plaintext.

### exploitation: Exploitation (command 3)

1. Recover setpoints from the side channel. Starting from a known anchor rank k, ranks k and k+1 fall in the low class and sigma_(k+2) is the first non-low point — so we binary-search that transition, then walk the odd and even subsequences across the whole table. The driver is solve_brine.py (the per-session RESUME token is redacted). Its core: Each candidate boundary is re-checked at x-1, x, (x+1) under a stable anchor before being accepted. 2. Brute the one stubborn entry against the GCM tag.

Documented artifact:
missing setpoint = 253627290   # sorts between 116270928 and 271114478

**Expected:** Output (plaintext.

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- Strong encryption doesn't help when the key's secret inputs leak elsewhere —
- A reps-up-to-2048 knob turns a noisy statistical leak into a clean oracle:
- Old source reveals the design flaw even when the live firmware differs — but
- AES-GCM authentication cuts both ways: once the unknown key-space is small

## Source

- Repository: `hax1ng/Cryovault-2026-Quals`
- Path: `crypto/brine/README.md`
- Commit: `f93878a9e631c8fa68c5a49d1e1add381aec4b5b`
- URL: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/crypto/brine/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
