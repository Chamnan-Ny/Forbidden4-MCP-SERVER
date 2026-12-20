# Gotta Catch'em All!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FEEA54C6E91FDA3E`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Gotta Catch'em All!.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Gotta%20Catch'em%20All!.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

==pokemon:hack_the_pokemon== (found in source code at the last) 50 6f 4b 65 4d 6f 4e 7b 42 75 6c 62 61 73 61 75 72 7d ==<REDACTED_FLAG>== or ==shift 14 <REDACTED_FLAG>== find / -name fire-type.txt 2>/dev/null

## Concept

==pokemon:hack_the_pokemon== (found in source code at the last) 50 6f 4b 65 4d 6f 4e 7b 42 75 6c 62 61 73 61 75 72 7d ==<REDACTED_FLAG>== or ==shift 14 <REDACTED_FLAG>== find / -name fire-type.txt 2>/dev/null

## Objective

Reproduce the documented solution for Gotta Catch'em All! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ssh
- ssh (command 2)
- ssh (command 3)

## Phases

### analysis: ssh

==pokemon:hack_the_pokemon== (found in source code at the last) 50 6f 4b 65 4d 6f 4e 7b 42 75 6c 62 61 73 61 75 72 7d ==<REDACTED_FLAG>== or ==shift 14 <REDACTED_FLAG>== find / -name fire-type.txt 2>/dev/null

```bash
unzip P0kEmOn.zip
```

**Expected:** locate water-type
...
### root

`ash:pikapika`
...
==Pikachu!==

- Find the Grass-Type Pokemon*<REDACTED_FLAG>*
- Find the Water-Type Pokemon*<REDACTED_FLAG>*
- Find the Fire-Type Pokemon*<REDACTED_FLAG>*
- Who is Root's Favorite Pokemon?*Pikachu!*

[[CTF collection Vol.2]]

### analysis: ssh (command 2)

==pokemon:hack_the_pokemon== (found in source code at the last) 50 6f 4b 65 4d 6f 4e 7b 42 75 6c 62 61 73 61 75 72 7d ==<REDACTED_FLAG>== or ==shift 14 <REDACTED_FLAG>== find / -name fire-type.txt 2>/dev/null

```bash
cat /var/www/html/water-type.txt
```

**Expected:** locate water-type
...
### root

`ash:pikapika`
...
==Pikachu!==

- Find the Grass-Type Pokemon*<REDACTED_FLAG>*
- Find the Water-Type Pokemon*<REDACTED_FLAG>*
- Find the Fire-Type Pokemon*<REDACTED_FLAG>*
- Who is Root's Favorite Pokemon?*Pikachu!*

[[CTF collection Vol.2]]

### analysis: ssh (command 3)

==pokemon:hack_the_pokemon== (found in source code at the last) 50 6f 4b 65 4d 6f 4e 7b 42 75 6c 62 61 73 61 75 72 7d ==<REDACTED_FLAG>== or ==shift 14 <REDACTED_FLAG>== find / -name fire-type.txt 2>/dev/null

```bash
find / -name water-type.txt 2>/dev/null
```

**Expected:** locate water-type
...
### root

`ash:pikapika`
...
==Pikachu!==

- Find the Grass-Type Pokemon*<REDACTED_FLAG>*
- Find the Water-Type Pokemon*<REDACTED_FLAG>*
- Find the Fire-Type Pokemon*<REDACTED_FLAG>*
- Who is Root's Favorite Pokemon?*Pikachu!*

[[CTF collection Vol.2]]

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Gotta Catch'em All!.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Gotta%20Catch'em%20All!.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
