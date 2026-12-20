# IBTeam Blackvalentine CTF 2015: Forensic1 100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E86A7897DCD9FD05`
> Repository: ctfs/write-ups-2015
> Original path: ibteam-blackvalentine-ctf-2015/forensic/forensic-1/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ibteam-blackvalentine-ctf-2015/forensic/forensic-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Ibteam Blackvalentine CTF 2015
**Difficulty:** 

## Description

by polym We are given a password-protected zip, which we can unpack using the provided password B4JAkL4uT1bUk0t4J4kaRT4. This yields a picture wallpaper.jpg and yet another password-protected zip clue.zip. Running exiftool on the JPEG gives us another clue: The XP Comment looks base64 encoded, so we decode it using base64: This looks like a MD5 hash, which we can crack using a hash cracker We can now unpack the password-protected zip: The clue/history.txt file contains a bunch of Indonesian text and the clue/jokerBrangkas.zip is another password-protected zip. Looking at history.txt, we see some upper-case and numbers that don't fit in the rest of the text, so we extract these characters hop

## Concept

by polym We are given a password-protected zip, which we can unpack using the provided password B4JAkL4uT1bUk0t4J4kaRT4. This yields a picture wallpaper.jpg and yet another password-protected zip clue.zip. Running exiftool on the JPEG gives us another clue: The XP Comment looks base64 encoded, so we decode it using base64: This looks like a MD5 hash, which we can crack using a hash cracker We can now unpack the password-protected zip: The clue/history.txt file contains a bunch of Indonesian text and the clue/jokerBrangkas.zip is another password-protected zip. Looking at history.txt, we see some upper-case and numbers that don't fit in the rest of the text, so we extract these characters hop

## Objective

Reproduce the documented solution for IBTeam Blackvalentine CTF 2015: Forensic1 100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file, exiftool

## Phases

### analysis: Write-up

by polym We are given a password-protected zip, which we can unpack using the provided password B4JAkL4uT1bUk0t4J4kaRT4. This yields a picture wallpaper.jpg and yet another password-protected zip clue.zip. Running exiftool on the JPEG gives us another clue: The XP Comment looks base64 encoded, so we decode it using base64: This looks like a MD5 hash, which we can crack using a hash cracker We can now unpack the password-protected zip: The clue/history.txt file contains a bunch of Indonesian text

```bash
exiftool wallpaper.jpg
[...]
XP Title                        : Musuh betmen
XP Comment                      : OWIxYTgxZmUwYzcyMGMwZGUyMWQ4MTVlNDM1ZDI5MWQ=
XP Author                       : IBTeam Jabodetabek
[...]
```

**Expected:** gives us another clue: The XP Comment looks base64 encoded, so we decode it using base64: This looks like a MD5 hash, which we can crack using a hash cracker We can now unpack the password-protected zip: The clue/history.

### analysis: Write-up (command 2)

by polym We are given a password-protected zip, which we can unpack using the provided password B4JAkL4uT1bUk0t4J4kaRT4. This yields a picture wallpaper.jpg and yet another password-protected zip clue.zip. Running exiftool on the JPEG gives us another clue: The XP Comment looks base64 encoded, so we decode it using base64: This looks like a MD5 hash, which we can crack using a hash cracker We can now unpack the password-protected zip: The clue/history.txt file contains a bunch of Indonesian text

```bash
echo OWIxYTgxZmUwYzcyMGMwZGUyMWQ4MTVlNDM1ZDI5MWQ= | base64 --decode
9b1a81fe0c720c0de21d815e435d291d
```

**Expected:** gives us another clue: The XP Comment looks base64 encoded, so we decode it using base64: This looks like a MD5 hash, which we can crack using a hash cracker We can now unpack the password-protected zip: The clue/history.

### analysis: Write-up (command 3)

by polym We are given a password-protected zip, which we can unpack using the provided password B4JAkL4uT1bUk0t4J4kaRT4. This yields a picture wallpaper.jpg and yet another password-protected zip clue.zip. Running exiftool on the JPEG gives us another clue: The XP Comment looks base64 encoded, so we decode it using base64: This looks like a MD5 hash, which we can crack using a hash cracker We can now unpack the password-protected zip: The clue/history.txt file contains a bunch of Indonesian text

```bash
python go.py 9b1a81fe0c720c0de21d815e435d291d
We did need [8] tries to crack this md5... damn :(
9b1a81fe0c720c0de21d815e435d291d MD5 :j0k3r
```

**Expected:** gives us another clue: The XP Comment looks base64 encoded, so we decode it using base64: This looks like a MD5 hash, which we can crack using a hash cracker We can now unpack the password-protected zip: The clue/history.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `ibteam-blackvalentine-ctf-2015/forensic/forensic-1/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ibteam-blackvalentine-ctf-2015/forensic/forensic-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
