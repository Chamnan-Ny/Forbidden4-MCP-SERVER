# Pragyan CTF 2015: Rubies on Rails

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-95F914E4D0179142`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/crypto/rubies_on_rails/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/crypto/rubies_on_rails/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by polym The ciphertext is encrypted using the telephone keypad: We decrypt this using this code: The title of this challenge, Rubies on Rails, hints that the railfence cipher is used. We can decrypt the ciphertext using an online tool: The flag is rubiesaretoosweet. Thanks to the Hexpresso CTF team!

## Concept

by polym The ciphertext is encrypted using the telephone keypad: We decrypt this using this code: The title of this challenge, Rubies on Rails, hints that the railfence cipher is used. We can decrypt the ciphertext using an online tool: The flag is rubiesaretoosweet. Thanks to the Hexpresso CTF team!

## Objective

Reproduce the documented solution for Pragyan CTF 2015: Rubies on Rails and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python

## Phases

### analysis: Write-up

by polym The ciphertext is encrypted using the telephone keypad: We decrypt this using this code: The title of this challenge, Rubies on Rails, hints that the railfence cipher is used. We can decrypt the ciphertext using an online tool: The flag is rubiesaretoosweet. Thanks to the Hexpresso CTF team!

```bash
python handycode.py "$(cat crypted.txt)"
reestuisrtowebaoe
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/crypto/rubies_on_rails/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/crypto/rubies_on_rails/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
