# CTF Crypto - Modern Cipher Attacks (Part 3) - Padding Oracle to CBC Bitflip Command Injection (BSidesSF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FBEC55ECBE7BC6DE`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#padding-oracle-to-cbc-bitflip-command-injection-bsidessf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Encrypted commands passed via URL parameter. Error messages reveal padding validity (padding oracle). Chain two attacks: (1) Padding oracle recovers the plaintext of the encrypted command. (2) CBC bitflipping modifies a ciphertext block to inject shell metacharacters (;$(cmd)) into the decrypted command, achieving RCE through crypto manipulation alone.

## Concept

Apply the documented Padding Oracle to CBC Bitflip Command Injection (BSidesSF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Padding Oracle to CBC Bitflip Command Injection (BSidesSF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Encrypted commands passed via URL parameter. Error messages reveal padding validity (padding oracle). Chain two attacks: (1) Padding oracle recovers the plaintext of the encrypted
- Padding Oracle to CBC Bitflip Command Injection (BSidesSF 2017)

## Tools

python

## Phases

### analysis: Recognize Padding Oracle to CBC Bitflip Command Injection (BSidesSF 2017)

Encrypted commands passed via URL parameter. Error messages reveal padding validity (padding oracle). Chain two attacks: (1) Padding oracle recovers the plaintext of the encrypted command. (2) CBC bitflipping modifies a ciphertext block to inject shell metacharacters (;$(cmd)) into the decrypted command, achieving RCE through crypto manipulation alone.

### exploitation: Padding Oracle to CBC Bitflip Command Injection (BSidesSF 2017)

Apply the documented padding oracle to cbc bitflip command injection (bsidessf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Step 1: Padding oracle recovers plaintext
plaintext = padding_oracle_decrypt(ciphertext, oracle_fn)

# Step 2: CBC bitflip — modify block N-1 to change decrypted block N
target_block = 5
desired = b';$(cat *.txt)   '  # 16 bytes, pad with spaces
original = plaintext[target_block * 16:(target_block + 1) * 16]
ct = bytearray(bytes.fromhex(ciphertext))
for i in range(16):
    ct[(target_block - 1) * 16 + i] ^= original[i] ^ desired[i]
forged = ct.hex()
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#padding-oracle-to-cbc-bitflip-command-injection-bsidessf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
