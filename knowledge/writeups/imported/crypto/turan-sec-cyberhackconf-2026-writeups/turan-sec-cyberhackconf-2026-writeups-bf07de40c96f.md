# Silent Transmission

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D833B13D6AE2B8DC`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: crypto/silent-transmission/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/crypto/silent-transmission/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

During analysis of WWII-era archives, an unknown radio transmission was discovered. The message was encrypted using the Enigma I machine. Intelligence analysts believe the plaintext contains the fragment: ENEMYMOVE Files: src/cipher.txt

## Concept

During analysis of WWII-era archives, an unknown radio transmission was discovered. The message was encrypted using the Enigma I machine. Intelligence analysts believe the plaintext contains the fragment: ENEMYMOVE Files: src/cipher.txt

## Objective

Reproduce the documented solution for Silent Transmission and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Crib (known plaintext): `ENEMYMOVE
- Step 1 — Find crib position
- Step 3 — Recover plugboard and settings
- Step 4 — Decrypt

## Tools

dcode

## Phases

### analysis: Crib (known plaintext): `ENEMYMOVE`

Ciphertext:

**Expected:** VUZRGYQAJZUGDJMCESYEFGPPBASUVUSYUEZYCVNBGINVXLSWKHBALWXGYHVCPXCRXYJVENSGMJVHVUFUKKQXLPULTRWARKOHBOMCGJBWCHST

### analysis: Step 1 — Find crib position

Enigma rule: a letter never encrypts to itself. Slide ENEMYMOVE across the ciphertext and check each position for conflicts. The correct position is where ciphertext UEZYCVNBG aligns with ENEMYMOVE: This gives the menu (pairing map):

**Expected:** E≠U ✓  N≠E ✓  E≠Z ✓  M≠Y ✓  Y≠C ✓  M≠V ✓  O≠N ✓  V≠B ✓  E≠G ✓
...
E→U, N→E, E→Z, M→Y, Y→C, M→V, O→N, V→B, E→G

### exploitation: Step 3 — Recover plugboard and settings

Working plugboard: AN EZ HK IJ LM OW PX QV RY ST Recovered Enigma settings:

Documented artifact:
Reflector:      UKW-C
Rotor order:    II III I
Ring settings:  K U I
Start position: J E X

### exploitation: Step 4 — Decrypt

Plug the settings into any Enigma I simulator (CrypTool 2, cryptii.com, dcode.fr):

**Expected:** Decrypted:
WEATHER REPORT INDICATES ENEMY MOVEMENT NORTH OF COAST STOP
REINFORCEMENTS REQUIRED IMMEDIATELY STOP MAINTAIN RADIO SILENCE

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `crypto/silent-transmission/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/crypto/silent-transmission/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
