# 420BasedIt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-399806F48E5211FA`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/crypto/420BasedIt/UiACTF/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/crypto/420BasedIt/UiACTF/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

The hint in the description “what’s cooking chef?” and “#420BasedIt”, made us think of CyberChef and base encodings. We figured “420BasedIt” might mean a combination of base encodings whose numbers add up to 420. After experimenting with different base layers in CyberChef, and letting Magic help out a bit, we found the right combination that decoded <REDACTED_FLAG>. So the flag was found with first using From Base 92 -> From Base 85 -> From Base 85 -> From Base 65 -> From Base 62 -> From Base 32 The total “base” value indeed summed to 420. Nice.

## Concept

The hint in the description “what’s cooking chef?” and “#420BasedIt”, made us think of CyberChef and base encodings. We figured “420BasedIt” might mean a combination of base encodings whose numbers add up to 420. After experimenting with different base layers in CyberChef, and letting Magic help out a bit, we found the right combination that decoded <REDACTED_FLAG>. So the flag was found with first using From Base 92 -> From Base 85 -> From Base 85 -> From Base 65 -> From Base 62 -> From Base 32 The total “base” value indeed summed to 420. Nice.

## Objective

Reproduce the documented solution for 420BasedIt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

cyberchef

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** I was gonna write a crypto challenge, but then I got high...

Anyway, what's cooking **chef**? #420BasedIt!

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
4'S\WyZP[/H5lb.63dR#0V$E=<6)yymg@YZ}K42#%6]OKvIRS*3r8:^7I^Y{g<Rg=#6eEyR!]Wcg)1RcVGlu.h%kY5][\Zf^@2DP@?:NYM2vbCE1

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/crypto/420BasedIt/UiACTF/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/crypto/420BasedIt/UiACTF/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
