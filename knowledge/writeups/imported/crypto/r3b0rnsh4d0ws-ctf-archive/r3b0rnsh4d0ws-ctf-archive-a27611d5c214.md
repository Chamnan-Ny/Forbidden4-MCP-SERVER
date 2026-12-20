# CyberStrike 2K26 - Operation Iron Vault (AES-ECB block splicing)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C4F024A24FB46E25`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/CyberStrike-2K26/Crypto/cyberstrike_iron_vault_ecb_splicing.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/CyberStrike-2K26/Crypto/cyberstrike_iron_vault_ecb_splicing.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Archive
**Difficulty:** 

## Description

Category: Crypto CTF: CyberStrike 2K26 Flag: <REDACTED_FLAG> (inferred; not recoverable from files — no key/plaintext) Type: ECB block splicing / cut-and-paste forgery

## Concept

Brute-forced fixed-width field assignments (order UID,NAME,ROLE,CLR,EXP) against the observed equality pattern. Every valid assignment places the CLEARANCE text ("LEVELx") inside block 4.

## Objective

Reproduce the documented solution for CyberStrike 2K26 - Operation Iron Vault (AES-ECB block splicing) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit
- Flag

## Tools

john

## Phases

### exploitation: Exploit

Swap the LEVEL5 clearance block (blk4) from token_9001 into token_3472: only blk4. Result decrypts to a coherent LEVEL5 badge under the server key.

Documented artifact:
forged = t1[blk0] + t1[blk1] + t1[blk2] + t2[blk3] + t2[blk4] + t1[blk5] + t1[blk6]

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- ECB leaks record structure via identical blocks; padding blocks repeat within/across records
- Block splicing forges coherent records without the key
- Fixed-width layouts are reconstructible by matching the equality pattern

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/CyberStrike-2K26/Crypto/cyberstrike_iron_vault_ecb_splicing.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/CyberStrike-2K26/Crypto/cyberstrike_iron_vault_ecb_splicing.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
