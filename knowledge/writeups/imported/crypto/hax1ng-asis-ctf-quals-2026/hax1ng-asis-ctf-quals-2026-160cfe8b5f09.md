# Pancake

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-58E41D985B6F61EC`
> Repository: hax1ng/ASIS-CTF-Quals-2026
> Original path: crypto/pancake/README.md
> Source: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/crypto/pancake/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

🥞 Pancake Stack — *"Chef Crypto served a batch of extra-fluffy key derivation layers, claiming they are mathematically unbreakable. But rumors say something went wrong during the baking process..."* A state-of-the-art cipher suite is leaking keystreams under mysterious circumstances. We are given the generator source src/pancake.py and a single JSON instance src/challenge.json. The challenge is a tall stack of AES, finite-field, and SHAKE-256 key-derivation layers — but two small design mistakes topple the whole thing.

## Concept

Reproduce the documented solution for Pancake and recover the flag.

## Objective

Reproduce the documented solution for Pancake and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/5 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Vulnerability / Core Concept
- Vulnerability / Core Concept (command 2)
- Vulnerability / Core Concept (command 3)

## Tools

python, hashcat

## Phases

### analysis: Initial Analysis

The instance's public fields: Key public values: The flag ciphertext y.c is 52 bytes; m gives 128 bytes of known plaintext — more than enough keystream to recover the whole flag.

**Expected:** d  = 32
a  = 9b23e5ef8f84336dec9159ccb3159ed5d081c64d0bca09615967eaacb7bc13cf
n1 = 847764ce50d13f6453a2704b
n2 = 431263c0382fe1a1106a9e2d

### analysis: Vulnerability / Core Concept

Bug 1 — 32-bit seed behind SHA-256. The first key derives from a 4-byte seed: The domain separators are public, so recovering seed from a is a 2^32 preimage search — trivial on a GPU. A hash cannot manufacture entropy the input never had. The recovered value is seed = 0x22c4d3ef, giving k1. Bug 2 — truncated AES output. diffuse_state keeps only the upper 96 bits of an AES block: Everything downstream depends only on n1 and this truncated j. So any alt with produces an identical diffuse_state. Th

```python
seed_to_hint(seed) = sha256(b"K1-SEED-HINT" + seed.to_bytes(4,"big"))
seed_to_k1(seed)   = sha256(b"K1-SEED"      + seed.to_bytes(4,"big"))
```

**Expected:** alt = a5720dc7719f529e8e9cb565

### analysis: Vulnerability / Core Concept (command 2)

Bug 1 — 32-bit seed behind SHA-256. The first key derives from a 4-byte seed: The domain separators are public, so recovering seed from a is a 2^32 preimage search — trivial on a GPU. A hash cannot manufacture entropy the input never had. The recovered value is seed = 0x22c4d3ef, giving k1. Bug 2 — truncated AES output. diffuse_state keeps only the upper 96 bits of an AES block: Everything downstream depends only on n1 and this truncated j. So any alt with produces an identical diffuse_state. Th

```python
j = extract_upper(e.encrypt(format_block(n2, 0)))   # j = AES_k1(n2 || 0^32) >> 32
```

**Expected:** alt = a5720dc7719f529e8e9cb565

### analysis: Vulnerability / Core Concept (command 3)

Bug 1 — 32-bit seed behind SHA-256. The first key derives from a 4-byte seed: The domain separators are public, so recovering seed from a is a 2^32 preimage search — trivial on a GPU. A hash cannot manufacture entropy the input never had. The recovered value is seed = 0x22c4d3ef, giving k1. Bug 2 — truncated AES output. diffuse_state keeps only the upper 96 bits of an AES block: Everything downstream depends only on n1 and this truncated j. So any alt with produces an identical diffuse_state. Th

Documented artifact:
upper96(AES_k1(alt || 0^32)) == upper96(AES_k1(n2 || 0^32))

**Expected:** alt = a5720dc7719f529e8e9cb565

### exploitation: Exploitation

The full solver is solve.py. The two expensive searches are baked in as verified constants (the solver re-checks them before use): Steps: 1. Verify sha256(b"K1-SEED-HINT" + seed) == a, derive k1. 2. Verify the truncated-AES collision: upper96(AES_k1(alt||0^32)) == upper96(AES_k1(n2||0^32)). 3. Derive the sealed-ticket key (depends only on k1, n1, alt — not k2) and decrypt_and_verify the ticket z. The recovered ticket contains the 128-byte known sample ciphertext. 4. Recover the keystream and XOR

```python
SEED = 0x22C4D3EF
ALT  = 0xA5720DC7719F529E8E9CB565
```

### exploitation: Exploitation (command 2)

The full solver is solve.py. The two expensive searches are baked in as verified constants (the solver re-checks them before use): Steps: 1. Verify sha256(b"K1-SEED-HINT" + seed) == a, derive k1. 2. Verify the truncated-AES collision: upper96(AES_k1(alt||0^32)) == upper96(AES_k1(n2||0^32)). 3. Derive the sealed-ticket key (depends only on k1, n1, alt — not k2) and decrypt_and_verify the ticket z. The recovered ticket contains the 128-byte known sample ciphertext. 4. Recover the keystream and XOR

```python
keystream       = xor_bytes(known_ciphertext, known_plaintext)   # m is zero bytes
flag            = xor_bytes(flag_ciphertext, keystream)
```

### exploitation: Exploitation (command 3)

The full solver is solve.py. The two expensive searches are baked in as verified constants (the solver re-checks them before use): Steps: 1. Verify sha256(b"K1-SEED-HINT" + seed) == a, derive k1. 2. Verify the truncated-AES collision: upper96(AES_k1(alt||0^32)) == upper96(AES_k1(n2||0^32)). 3. Derive the sealed-ticket key (depends only on k1, n1, alt — not k2) and decrypt_and_verify the ticket z. The recovered ticket contains the 128-byte known sample ciphertext. 4. Recover the keystream and XOR

```bash
python3 solve.py src/challenge.json
#
```

## Lessons Learned

- A hash cannot create entropy: SHA-256 over a 32-bit seed is a 2^32 search.
- Truncation changes the security level — keeping only 96 of 128 output bits let the
- KDF complexity does not fix equal *inputs*; the many AES/GF/SHAKE layers all became
- Never reuse an AES-GCM key/nonce pair — GCM is CTR mode, and reuse leaks C1 ⊕ C2.
- Known zero plaintext is worst-case: its ciphertext is the raw keystream.

## Source

- Repository: `hax1ng/ASIS-CTF-Quals-2026`
- Path: `crypto/pancake/README.md`
- Commit: `6fbef758995349449251592772d5605ed40b7da5`
- URL: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/crypto/pancake/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
