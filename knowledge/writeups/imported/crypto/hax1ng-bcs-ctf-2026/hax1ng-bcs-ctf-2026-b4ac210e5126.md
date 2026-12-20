# Quantum Oracle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3AE6C469BC41A51`
> Repository: hax1ng/bcs-ctf-2026
> Original path: crypto/quantum-oracle/README.md
> Source: https://github.com/hax1ng/bcs-ctf-2026/blob/0fa033bed8311d2d33e6f1ba4046f641ceefeefe/crypto/quantum-oracle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

WELCOME TO THE QUANTUM ORACLE: LWE API DUNGEON v1.0.4 [WARNING]: Traditional RSA/ECC solvers will find no purchase here. The matrix gates are locked with lattice noise. You stand before the Matrix Vault Gate. A remote-only challenge: connect to the service (CHALLENGE_HOST:5001), and it drops you into a command-line "dungeon" built around the Learning With Errors (LWE) problem — the math behind a lot of post-quantum cryptography. No attachment, no source. Just a socket and some scary flavor text.

## Concept

Reproduce the documented solution for Quantum Oracle and recover the flag.

## Objective

Reproduce the documented solution for Quantum Oracle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/4 snippets parsed; none executed.

## Indicators

- Initial Analysis / Recon
- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

python, sage

## Phases

### recon: Initial Analysis / Recon

Connecting prints a 20×20 integer matrix called A (every entry between 0 and 126), followed by a menu: Poking at it: Option 1 is a decoy — it prints a fixed status sentence, not a usable ciphertext. Option 2 wants a comma-separated vector of 20 numbers (the "secret key"). The matrix A is different on every fresh connection, so a key from one session won't work in another. The flavor text screams "LWE / lattice / don't bother with RSA," and the honest intended-hard path would be a lattice reducti

**Expected:** [1] Get Ciphertext Sample
[2] Submit Secret Key
[3] Exit

### exploitation: Exploitation

The full automated solve is in solve.py. It runs end to end: connect, read A, brute the seed, derive the key, submit it, and scrape the flag. 1. Read the matrix. Grab the banner up to Options: and parse the [[...]] matrix with ast.literal_eval, then flatten it to a 400-element list (this is the order the PRNG produced the values): 2. Brute-force the seed. Try small seeds, replay random.Random(seed).randrange(127), and compare against flat. A quick 5-value prefilter skips almost every wrong seed

```python
A = ast.literal_eval(match.group().decode())   # 20x20
flat = [x for row in A for x in row]            # 400 values, row-major
```

**Expected:** 123,23,45,30,94,113,64,124,59,36,110,4,25,102,7,62,105,56,101,34

### exploitation: Exploitation (command 2)

The full automated solve is in solve.py. It runs end to end: connect, read A, brute the seed, derive the key, submit it, and scrape the flag. 1. Read the matrix. Grab the banner up to Options: and parse the [[...]] matrix with ast.literal_eval, then flatten it to a 400-element list (this is the order the PRNG produced the values): 2. Brute-force the seed. Try small seeds, replay random.Random(seed).randrange(127), and compare against flat. A quick 5-value prefilter skips almost every wrong seed

```python
def find_seed(flat, limit):
    for seed in range(limit):
        rng = random.Random(seed)
        if [rng.randrange(127) for _ in range(5)] != flat[:5]:
            continue                                   # cheap reject
        rng = random.Random(seed)
        if [rng.randrange(127) for _ in range(400)] == flat:
            return seed, rng    # rng is now positioned right after A
    raise ValueError("no Python random seed below limit reproduces A")
```

**Expected:** 123,23,45,30,94,113,64,124,59,36,110,4,25,102,7,62,105,56,101,34

### exploitation: Exploitation (command 3)

The full automated solve is in solve.py. It runs end to end: connect, read A, brute the seed, derive the key, submit it, and scrape the flag. 1. Read the matrix. Grab the banner up to Options: and parse the [[...]] matrix with ast.literal_eval, then flatten it to a 400-element list (this is the order the PRNG produced the values): 2. Brute-force the seed. Try small seeds, replay random.Random(seed).randrange(127), and compare against flat. A quick 5-value prefilter skips almost every wrong seed

```python
secret =  for _ in range(20)]
```

**Expected:** 123,23,45,30,94,113,64,124,59,36,110,4,25,102,7,62,105,56,101,34

### flag_recovery: Flag Retrieval

On a correct key the service replies Success! and prints the flag. One wrinkle: the service emits an uppercase <REDACTED_FLAG>

```python
accepted_flag = "<REDACTED_FLAG>" + flag.group().split("{", 1)[1]
```

## Lessons Learned

- "Looks like crypto, is actually a PRNG." Don't tunnel-vision on the advertised hard problem (LWE/lattices) — check
- Python's random is not a secret-keeper. The Mersenne Twister is deterministic; a small/guessable seed means the
- Leaked output = recoverable state. Printing 400 consecutive outputs hands an attacker the generator's position.
- The flag often tells you the intended lesson. lwe_no1se_15_t00_pr3d1ct@bl3_f0r_lll is a wink: the noise was too

## Source

- Repository: `hax1ng/bcs-ctf-2026`
- Path: `crypto/quantum-oracle/README.md`
- Commit: `0fa033bed8311d2d33e6f1ba4046f641ceefeefe`
- URL: https://github.com/hax1ng/bcs-ctf-2026/blob/0fa033bed8311d2d33e6f1ba4046f641ceefeefe/crypto/quantum-oracle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
