# Level Info

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6DEDD1CDC7E7FCF4`
> Repository: beta-j/WIP---Krypton-Wargame-Writeup
> Original path: Level1->Level2.md
> Source: https://github.com/beta-j/WIP---Krypton-Wargame-Writeup/blob/69c428ee0fed14c3478c66b1f2955dde4c340931/Level1->Level2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

From the level info we know that we're looking for a file called krypton2 that contains some ciphertext, we can search for this using the find command: We can see that there is a directory called krypton_pass in /etc/ which likely contains the passwords for all krypton users, but we do not have read permissions to see the contents of /etc/krypton_pass/krypton2. However there is another interesting file called krytpon2 in the directory /etc/krypton/krypton1 and we do have read permissions for this one: So it looks like we have our ciphertext now: YRIRY GJB CNFFJBEQ EBGGRA. In the level info we are told that This file has kept the plain text word boundaries and carried them to the cipher text.

## Concept

From the level info we know that we're looking for a file called krypton2 that contains some ciphertext, we can search for this using the find command: We can see that there is a directory called krypton_pass in /etc/ which likely contains the passwords for all krypton users, but we do not have read permissions to see the contents of /etc/krypton_pass/krypton2. However there is another interesting file called krytpon2 in the directory /etc/krypton/krypton1 and we do have read permissions for this one: So it looks like we have our ciphertext now: YRIRY GJB CNFFJBEQ EBGGRA. In the level info we are told that This file has kept the plain text word boundaries and carried them to the cipher text.

## Objective

Reproduce the documented solution for Level Info and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Log-In Info
- Procedure
- Procedure (command 2)
- Procedure (command 3)

## Tools

file, cyberchef

## Phases

### analysis: Log-In Info

Username: krypton1 Password: <REDACTED_SECRET>

```bash
ssh krypton1@krypton.labs.overthewire.org -p 2231
```

### analysis: Procedure

From the level info we know that we're looking for a file called krypton2 that contains some ciphertext, we can search for this using the find command: We can see that there is a directory called krypton_pass in /etc/ which likely contains the passwords for all krypton users, but we do not have read permissions to see the contents of /etc/krypton_pass/krypton2. However there is another interesting file called krytpon2 in the directory /etc/krypton/krypton1 and we do have read permissions for thi

```bash
krypton1@bandit:~$ find / -name "krypton2" 2>/dev/null
/krypton/krypton2
/krypton/krypton1/krypton2
/etc/krypton_pass/krypton2
/home/krypton2
```

### analysis: Procedure (command 2)

From the level info we know that we're looking for a file called krypton2 that contains some ciphertext, we can search for this using the find command: We can see that there is a directory called krypton_pass in /etc/ which likely contains the passwords for all krypton users, but we do not have read permissions to see the contents of /etc/krypton_pass/krypton2. However there is another interesting file called krytpon2 in the directory /etc/krypton/krypton1 and we do have read permissions for thi

```bash
krypton1@bandit:~$ cat /etc/krypton_pass/krypton2
cat: /etc/krypton_pass/krypton2: Permission denied
krypton1@bandit:~$ cat /krypton/krypton1/krypton2
YRIRY GJB CNFFJBEQ EBGGRA
```

### analysis: Procedure (command 3)

From the level info we know that we're looking for a file called krypton2 that contains some ciphertext, we can search for this using the find command: We can see that there is a directory called krypton_pass in /etc/ which likely contains the passwords for all krypton users, but we do not have read permissions to see the contents of /etc/krypton_pass/krypton2. However there is another interesting file called krytpon2 in the directory /etc/krypton/krypton1 and we do have read permissions for thi

Documented artifact:
[
  { "op": "ROT13",
    "args": [true, true, false, 13] }
]

## Source

- Repository: `beta-j/WIP---Krypton-Wargame-Writeup`
- Path: `Level1->Level2.md`
- Commit: `69c428ee0fed14c3478c66b1f2955dde4c340931`
- URL: https://github.com/beta-j/WIP---Krypton-Wargame-Writeup/blob/69c428ee0fed14c3478c66b1f2955dde4c340931/Level1->Level2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
