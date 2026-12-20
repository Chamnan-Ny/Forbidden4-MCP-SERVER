# WinnieThePwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FE841D9C3033D90D`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/sanity/EPTBOX/WinnieThePwn/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/sanity/EPTBOX/WinnieThePwn/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

From the challenge description we get that there is a flag hidden on our EPTBOX, and that the following command was executed to encrypt the flag: I therefore looked for the .ept.txt.enc file by using find: Find found the file located in /usr/share/.ept.txt.enc . I then decrypted it with openssl using the -d option: And read the flag with cat

## Concept

From the challenge description we get that there is a flag hidden on our EPTBOX, and that the following command was executed to encrypt the flag: I therefore looked for the .ept.txt.enc file by using find: Find found the file located in /usr/share/.ept.txt.enc . I then decrypted it with openssl using the -d option: And read the flag with cat

## Objective

Reproduce the documented solution for WinnieThePwn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, openssl

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
openssl enc -des-ede3-cbc -salt -pbkdf2 -iter 250000 \
-in flag.txt -out .ept.txt.enc \
-pass pass:epteptepteptepteptepteptepteptepteptepteptept
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
find / -iname ".ept.txt.enc" -type f 2>/dev/null
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
openssl enc -d -des-ede3-cbc -salt -pbkdf2 -iter 250000 \
-in /usr/share/.ept.txt.enc -out decrypted_flag.txt \
-pass pass:epteptepteptepteptepteptepteptepteptepteptept
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
cat decrypted_flag.txt

<REDACTED_FLAG>
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/sanity/EPTBOX/WinnieThePwn/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/sanity/EPTBOX/WinnieThePwn/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
