# offbytwo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B4D858073C522DA0`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: crypto/offbytwo/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/crypto/offbytwo/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "nc HOST PORT" No files were provided.

## Concept

Description: "nc HOST PORT" No files were provided.

## Objective

Reproduce the documented solution for offbytwo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

netcat, python

## Phases

### analysis: Writeup

After connecting to the remote server, we observe the following functionality: We can create an account by providing a username, which returns an AES-CBC encrypted token. We can authenticate using this token. We can retrieve user information, which includes a profile string. The profile string contains a field admin=false, which immediately draws attention. A first attempt is to manipulate the username directly, for example by using a value such as "mee&&admin=true". This approach fails because

```python
import sys

token_hex = input("Token: ")
token = <REDACTED_SECRET>

pre = b"username="
target_orig = b"aaaaaaa%%admin<true"
target_goal = b"aaaaaaa&&admin=true" 

pos = len(pre)

for i in range(len(target_goal)):
    g_offset = pos + i
    block_index = g_offset // 16
    index_in_block = g_offset % 16
    
    orig_byte = target_orig[i]
    goal_byte = target_goal[i]
    delta = orig_byte ^ goal_byte
    prev_block_start = (block_index) * 16
    
    flip_index = prev_block_start + index_in_block

    if flip_index < len(token):
        token[flip_index] ^= delta
    else:
         print(f"Erreur: Token trop court.")
         sys.exit(1)

print(f"Token modifié: {token.hex()}")
```

**Expected:** returns an AES-CBC encrypted token.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `crypto/offbytwo/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/crypto/offbytwo/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
