# CTF Crypto - PRNG & Key Recovery - Password Cracking Strategy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6C3AB8FA53F2BAC0`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#password-cracking-strategy
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

s: Hashcat modes reference: When password relates to another in challenge: Try variations: password + year, password + 123 Try reversed: drowssap Try with common suffixes: !, @, #, 1, 123 If SMB/FTP password known, ZIP password often related

## Concept

Apply the documented Password Cracking Strategy technique when a challenge shows the same pattern.

## Objective

Apply the documented Password Cracking Strategy technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- s: Hashcat modes reference: When password relates to another in challenge: Try variations: password + year, password + 123 Try reversed: drowssap Try with common suffixes: !, @, #,
- Password Cracking Strategy

## Tools

hashcat

## Phases

### analysis: Recognize Password Cracking Strategy

s: Hashcat modes reference: When password relates to another in challenge: Try variations: password + year, password + 123 Try reversed: drowssap Try with common suffixes: !, @, #, 1, 123 If SMB/FTP password known, ZIP password often related

### exploitation: Password Cracking Strategy

Apply the documented password cracking strategy technique with challenge-specific parameters and inspect the result.

**Expected:** base_password + year     → actnowonclimatechange2026
username + digits        → nemo123, admin2026
theme + numbers          → flag2026, ctf2025
leet speak               → p@ssw0rd, s3cr3t

### analysis: Password Cracking Strategy (implementation 2)

Apply the documented password cracking strategy technique with challenge-specific parameters and inspect the result.

```bash
# Common modes
-m 0      # MD5
-m 1000   # NTLM
-m 5600   # NTLMv2
-m 13600  # WinZip AES
-m 13000  # RAR5
-m 11600  # 7-Zip

# Attack modes
-a 0      # Dictionary
-a 3      # Brute force mask
-a 6      # Hybrid (word + mask)
-a 7      # Hybrid (mask + word)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#password-cracking-strategy

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
