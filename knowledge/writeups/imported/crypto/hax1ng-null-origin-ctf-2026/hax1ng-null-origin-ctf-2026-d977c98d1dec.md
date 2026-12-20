# 30-deadlight

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D93E0D0046C4BE8`
> Repository: hax1ng/null-origin-ctf-2026
> Original path: boot2root/30-deadlight/README.md
> Source: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/boot2root/30-deadlight/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The keeper still signs for everything. Deadlight is the last machine in the chain. Its root flag isn't a file you can read — it's a sealed (encrypted) blob whose decryption key is built partly from *the previous machine's root flag*. The flavor line nudges toward the keeper/seal signing mechanism that guards it.

## Concept

Reproduce the documented solution for 30-deadlight and recover the flag.

## Objective

Reproduce the documented solution for 30-deadlight and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Recon & Initial Analysis
- Step 1 — brute-force Stillwater's root password against its seal (`solve_stillwater_seal.py`)
- Step 2 — feed the Stillwater flag into Deadlight and decrypt (`solve_deadlight.py`)

## Tools

python, file

## Phases

### recon: Recon & Initial Analysis

We pulled the disk out of the OVA the reliable way (unpack OVA → convert VMDK → debugfs rdump the ext4 filesystem). The key artifacts: bench.conf is the MVP of this box. A commitment is just a published hash of a secret — a sealed envelope that lets you *check* a candidate without the value being written down: Three secrets already verified against their envelopes: So Deadlight was 3/4 solved. The only missing value was the one whose SHA-256 equals chainhash — the 29-stillwater root flag. chainh

Documented artifact:
seedhash    = 4f971d4e...892b024    # SHA256 of the 16-char seed
roothash    = cc9d836a...1c13c5d    # SHA256 of the root password
sealhash256 = e1deec12...423ddad    # SHA256 of the seal phrase
chainhash   = e38b863b...558679     # SHA256 of the PREVIOUS machine's root flag <- the unknown

**Expected:** extracted/rootfs/var/lib/lamp/user.txt      <- user flag, in the clear
extracted/rootfs/etc/lamp/sealed.bin        <- ROOT flag, encrypted (50 bytes)
extracted/rootfs/etc/lamp/bench.conf        <- SHA-256 "commitments" for the secrets
extracted/rootfs/usr/local/bin/deadlight    <- the program that seals/unseals
...
seed  OK  C4WSWUHX6IPRF4SZ
root  OK  Chimneystem54449&
seal  OK  F0rdb0th0m94280#

### exploitation: Step 1 — brute-force Stillwater's root password against its seal (`solve_stillwater_seal.py`)

Chain-wide credential standard: Capitalize(token) + seam(2) + 3 digits + symbol(!@#$%&). Stillwater root = token=, seam=52, staff → Wellflash52NNN[!@#$%&], exactly 6000 candidates. Loop each through the seal decryptor and check against chainhash: Provably correct, not a decoy. (Side note: cracking the $6$ shadow over the same 6000 candidates came up empty — the seal was the *only* correct oracle. Attack the mechanism that actually gates the goal.)

**Expected:** root password : 
<REDACTED_SECRET>     : \n
SHA256("") == e38b863b...558679  ✅

### flag_recovery: Step 2 — feed the Stillwater flag into Deadlight and decrypt (`solve_deadlight.py`)

Deadlight's decryptor is a sibling of Stillwater's — a SHA-256 rolling-XOR stream keyed by the four secrets in order: The 50-byte sealed.bin decodes to exactly 50 bytes — no padding, no header, so the whole file *is* the flag: Full scripts: solve_stillwater_seal.py (recover + prove the chain input), solve_deadlight.py (final decrypt). Flags recorded in flag.txt.

```python
k = hashlib.sha256((chain + rootpw + seal + seed).encode()).digest()
# chain  = ""  (just proven)
# rootpw = "Chimneystem54449&" ; seal = "F0rdb0th0m94280#" ; seed = "C4WSWUHX6IPRF4SZ"
stream = hashlib.sha256(k + b"deadlight-seal").digest()   # roll every 32 bytes
# plaintext = sealed.bin XOR keystream
```

**Expected:** $ python3 solve_deadlight.py
=== Deadlight sealed.bin decrypted ===
''

## Lessons Learned

- Commitments are your best friend. Published hashes (chainhash, seal.check) verify a candidate with zero ambiguity — invaluable in a challenge littered with fake flags. If a value doesn't match its committed hash, it's bait.
- Attack the mechanism that gates the goal, not the one that looks standard. The password lived in both a slow $6$ hash and a fast seal key; the seal won instantly.
- Reverse crypto by its constants. The SHA-256 / SHA-1 init vectors (6a09e667..., 67452301...) reveal the primitive set without reading the internals.
- Verify your reversing on a known value first (seal.check), so a failed decrypt points at the password, not a misread of the binary.
- Time-based / live-only checks are often just gates — read enough disassembly to know what's load-bearing and what's theater.
- Chains reward bookkeeping. Keep every root flag exactly as submitted — one stray newline and the hash check saves you.

## Source

- Repository: `hax1ng/null-origin-ctf-2026`
- Path: `boot2root/30-deadlight/README.md`
- Commit: `57584281593077d9fa43d9607d8e3ee7b9d4030a`
- URL: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/boot2root/30-deadlight/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
