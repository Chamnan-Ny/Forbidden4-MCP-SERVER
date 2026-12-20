# Roof of Africa

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C590CCF95EE25FEC`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: steg/Roof of Africa/Roof of Africa.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/steg/Roof%20of%20Africa/Roof%20of%20Africa.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

1. "Africa's highest peak" is Mount Kilimanjaro. Its "most famous number" is its height: 5,895 m (19,341 ft). 2. "Locked away" in a JPEG suggests steghide with a passphrase. 5895 works: steghide info roof_of_africa.jpg -p 5895 embedded file "roof_flag_v2.txt": 38 bytes, rijndael-128 cbc, compressed steghide extract -sf roof_of_africa.jpg -p 5895 → <REDACTED_FLAG> ("Hakuna matata" is Swahili, which fits the Tanzania/Kilimanjaro theme.)

## Concept

1. "Africa's highest peak" is Mount Kilimanjaro. Its "most famous number" is its height: 5,895 m (19,341 ft). 2. "Locked away" in a JPEG suggests steghide with a passphrase. 5895 works: steghide info roof_of_africa.jpg -p 5895 embedded file "roof_flag_v2.txt": 38 bytes, rijndael-128 cbc, compressed steghide extract -sf roof_of_africa.jpg -p 5895 → <REDACTED_FLAG> ("Hakuna matata" is Swahili, which fits the Tanzania/Kilimanjaro theme.)

## Objective

Reproduce the documented solution for Roof of Africa and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, exiftool, steghide

## Phases

### exploitation: Solution

1. "Africa's highest peak" is Mount Kilimanjaro. Its "most famous number" is its height: 5,895 m (19,341 ft). 2. "Locked away" in a JPEG suggests steghide with a passphrase. 5895 works: steghide info roof_of_africa.jpg -p 5895 embedded file "roof_flag_v2.txt": 38 bytes, rijndael-128 cbc, compressed steghide extract -sf roof_of_africa.jpg -p 5895 → <REDACTED_FLAG> ("Hakuna matata" is Swahili, which fits the Tanzania/Kilimanjaro theme.)

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `steg/Roof of Africa/Roof of Africa.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/steg/Roof%20of%20Africa/Roof%20of%20Africa.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
