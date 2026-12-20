# TCM Security: CTF @ DEF CON 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40DDCE90030F114D`
> Repository: krnlbash/tcm-noob-village-ctf-2026
> Original path: Password-Cracking/ntlm-hash-dump/writeup.md
> Source: https://github.com/krnlbash/tcm-noob-village-ctf-2026/blob/b7718516d5d0adc13db897dfa88b201300f90c8d/Password-Cracking/ntlm-hash-dump/writeup.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Tcm Noob Village CTF 2026
**Difficulty:** 

## Description

Category: Password Cracking / Windows Internals Files provided: SAM-style hash dump (5 accounts)

## Concept

Category: Password Cracking / Windows Internals Files provided: SAM-style hash dump (5 accounts)

## Objective

Identify the hash type used in the dump, then recover the plaintext password for the one account using a weak password.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Identifying the Hash Type
- 3. Cracking Approach
- 4. Results

## Tools

python, openssl, pycryptodome

## Phases

### analysis: 2. Identifying the Hash Type

The format matches the classic Windows SAM dump layout produced by tools like secretsdump.py, pwdumpx, or a raw reg save of the SAM/SYSTEM hives: Key identifying details: Every account's LM hash field is aad3b435b51404eeaad3b435b51404ee — this is the fixed constant Windows writes when LM hashing is disabled (which it is, by default, on any modern Windows build). It is *not* an actual password hash and can be ignored. The 32-character hex value in the 4th field is the NTLM hash — MD4(UTF-16LE(pas

**Expected:** username:RID:LM_hash:NTLM_hash:::

### analysis: 3. Cracking Approach

Since NTLM is unsalted MD4, each candidate password just needs to be UTF-16LE encoded and hashed with MD4, then compared against the dumped hash: (Python's built-in hashlib doesn't support MD4 directly on modern OpenSSL builds, since MD4 is deprecated — pycryptodome's Crypto.Hash.MD4 was used instead.) A wordlist was built combining generic weak-password patterns (password, 123456, qwerty, letmein, etc.) with context clues from the usernames themselves — fmulder, dskully, and wskinner are a clea

```python
from Crypto.Hash import MD4

def ntlm(pw):
    h = MD4.new()
    h.update(pw.encode('utf-16le'))
    return h.hexdigest()
```

**Expected:** show-related terms were added: trustno1, xfiles, scully, mulder, skinner, believe, truthisoutthere, etc.

### analysis: 4. Results

trustno1 is a well-known *X-Files* catchphrase, which made it both a fitting themed password for fmulder (Fox Mulder) and a predictable one — exactly the kind of pop-culture-based weak password that wordlist attacks are built to catch. Verification:

```python
ntlm("trustno1") == "f773c5db7ddebefa4b0dae7ee8c50aea"  # True
```

## Source

- Repository: `krnlbash/tcm-noob-village-ctf-2026`
- Path: `Password-Cracking/ntlm-hash-dump/writeup.md`
- Commit: `b7718516d5d0adc13db897dfa88b201300f90c8d`
- URL: https://github.com/krnlbash/tcm-noob-village-ctf-2026/blob/b7718516d5d0adc13db897dfa88b201300f90c8d/Password-Cracking/ntlm-hash-dump/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
