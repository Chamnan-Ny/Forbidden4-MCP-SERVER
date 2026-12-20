# Ghost in the Group

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0AF58EF83CAD5A90`
> Repository: hax1ng/kBxAc-CTF-2026
> Original path: crypto/ghost-in-the-group/README.md
> Source: https://github.com/hax1ng/kBxAc-CTF-2026/blob/264f7206f9b5b6270bed2cb8b0ce64cc647984f5/crypto/ghost-in-the-group/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Finite-field Diffie-Hellman with a badly chosen prime. The numbers look enormous (246-bit p), but size isn't everything: p − 1 factors almost entirely into small primes, so the discrete log is cheap via Pohlig-Hellman. Recover the client's private exponent, rebuild the shared secret, run it through the supplied HKDF, and decrypt the AES-256-GCM message.

## Concept

Reproduce the documented solution for Ghost in the Group and recover the flag.

## Objective

Reproduce the documented solution for Ghost in the Group and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- What We're Given
- The Vulnerability / Core Concept
- Building the Exploit
- Building the Exploit (command 2)

## Tools

python, sage

## Phases

### analysis: What We're Given

The captured handshake (report.txt, also packed in ghostgroup.zip) hands us p, generator g, both public values A, B, and all the key-derivation/decryption parameters: Recovering a from A = g^a mod p is the discrete logarithm problem — which should be far too expensive in a well-chosen group. This group is not well chosen.

Documented artifact:
p = 88000753428701489113490993450865560865075124813304102617544373043200000001
g = 18935151604271057755988199578124546584801734055481457746415726705868881325
A = 856648410561794340416538813121044592228714914232497557125907449024211481
B = 31388649449514431261745477998552915328450496654874229059581132104017862585

HKDF = SHA-256,  salt = 4a927d5cbda2656dd113c68d0bf48f82,  info = ghost-in-the-group/aes-gcm
AES-256-GCM,  nonce = 3aa4af98c6b9091299366131

### analysis: The Vulnerability / Core Concept

For a prime modulus, the nonzero residues form a group of size p − 1. Factoring it: Although p is 246 bits, almost all of p − 1 is small primes — the largest factor is only 48 bits. That's exactly where Pohlig-Hellman shines: instead of one discrete log over ~2²⁴⁶ elements, solve a handful of tiny discrete logs on the prime-power factors and glue them back together with CRT. Think of one huge combination lock that's really a stack of small independent locks. Sage also confirms ord(g) = p − 1, so

Documented artifact:
p-1 = 2^24 · 3^12 · 5^8 · 7^6 · 11^4 · 13^3 · 17^3 · 19^2 · 23^2 · 29^2 · 31^2
      · 37 · 41 · 43 · 47 · 53 · 59 · 61 · 67 · 224723727924929

### exploitation: Building the Exploit

Sage's discrete_log performs Pohlig-Hellman for us. See solve.sage: We only need *one* party's private exponent to recreate the shared secret. Serialise it as a 31-byte big-endian integer (246 bits → 31 bytes), feed it to HKDF-SHA256, then split the 16-byte GCM tag off the payload and decrypt:

```python
a = discrete_log(Mod(A, p), Mod(g, p))     # client's private exponent
assert power_mod(g, a, p) == A             # verify it reproduces A
shared_secret = power_mod(B, a, p)         # B^a == g^(ab) == shared secret
```

### exploitation: Building the Exploit (command 2)

Sage's discrete_log performs Pohlig-Hellman for us. See solve.sage: We only need *one* party's private exponent to recreate the shared secret. Serialise it as a 31-byte big-endian integer (246 bits → 31 bytes), feed it to HKDF-SHA256, then split the 16-byte GCM tag off the payload and decrypt:

```python
encoded_secret = int(shared_secret).to_bytes((int(p).bit_length() + 7)//8, "big")
key = HKDF(encoded_secret, 32, salt, SHA256, context=b"ghost-in-the-group/aes-gcm")
cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
plaintext = cipher.decrypt_and_verify(encrypted[:-16], encrypted[-16:])
```

### analysis: Running It

The GCM tag verifying is confirmation that the exponent, secret encoding, HKDF parameters, and ciphertext split are all correct.

Documented artifact:
$ sage solve.sage
a = 53944777076991060880461909956496619677578017501388253514125195691409173417
shared secret = 
AES key = 7d97413de22cfc672a6e88225937ebe17dc04b198e06874a558041ca412442d0
FLAG =

## Lessons Learned

- Large-looking parameters are not automatically secure. For finite-field Diffie-Hellman the *structure* of the group matters as much as the size of the modulus.
- A smooth group order (p − 1 made of small factors) breaks the discrete log via Pohlig-Hellman. Safe DH primes are chosen so p − 1 has a large prime factor (ideally a safe prime p = 2q + 1).
- Once one private exponent is recovered, the rest of the protocol runs exactly as designed — just for the attacker too.

## Source

- Repository: `hax1ng/kBxAc-CTF-2026`
- Path: `crypto/ghost-in-the-group/README.md`
- Commit: `264f7206f9b5b6270bed2cb8b0ce64cc647984f5`
- URL: https://github.com/hax1ng/kBxAc-CTF-2026/blob/264f7206f9b5b6270bed2cb8b0ce64cc647984f5/crypto/ghost-in-the-group/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
