# RAuth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-61C60DF224FE307C`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Challenges/Reversing/RAuth/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Challenges/Reversing/RAuth/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** easy

## Description

Public ctf 11 write-up for RAuth.

## Concept

Reproduce the documented solution for RAuth and recover the flag.

## Objective

Reproduce the documented solution for RAuth and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

netcat

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** [vdso]:00007F48B7B22560 global    salsa20_7F48B7B22560    $c0    b'expand 32-byte k'

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
┌──(randark㉿kali)-[~/tmp]
└─$ nc {target_ip} 47521
Welcome to secure login portal!
Enter the password to access the system:
TheCrucialRustEngineering@2021;)
Successfully Authenticated
Flag: "<REDACTED_FLAG>"
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Challenges/Reversing/RAuth/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Challenges/Reversing/RAuth/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
