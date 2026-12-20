# 2014 Secuinside CTF Prequal: Mic Check

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B72C136A101373C7`
> Repository: ctfs/write-ups-2014
> Original path: secuinside-ctf-prequal-2014/mic-check/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/secuinside-ctf-prequal-2014/mic-check/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Secuinside CTF Prequal 2014
**Difficulty:** 

## Description

The given string looks like a base64 encoded string. However, decoding it does not reveal anything legible: So it might be encrypted with a cipher, lets try the go-to caesar cipher and decrypt all rot combinations, e.g. using this code. Note that my code tries several options (Rotate lowercase only, rotate uppercase only, rotate seperate from each other or rotate over lower concatted with upper alphabet). After decrypting each result, we find that V2VsY29tZSB0byBvdXIgb2ZmaWNpYWwgd2Vic2l0ZTogbHMtYWwub3J is the base64 encoded string we are looking for. It yields the flag Welcome to our official website: ls-al..

## Concept

The given string looks like a base64 encoded string. However, decoding it does not reveal anything legible: So it might be encrypted with a cipher, lets try the go-to caesar cipher and decrypt all rot combinations, e.g. using this code. Note that my code tries several options (Rotate lowercase only, rotate uppercase only, rotate seperate from each other or rotate over lower concatted with upper alphabet). After decrypting each result, we find that V2VsY29tZSB0byBvdXIgb2ZmaWNpYWwgd2Vic2l0ZTogbHMtYWwub3J is the base64 encoded string we are looking for. It yields the flag Welcome to our official website: ls-al..

## Objective

Reproduce the documented solution for 2014 Secuinside CTF Prequal: Mic Check and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python

## Phases

### analysis: Write-up

The given string looks like a base64 encoded string. However, decoding it does not reveal anything legible: So it might be encrypted with a cipher, lets try the go-to caesar cipher and decrypt all rot combinations, e.g. using this code. Note that my code tries several options (Rotate lowercase only, rotate uppercase only, rotate seperate from each other or rotate over lower concatted with upper alphabet). After decrypting each result, we find that V2VsY29tZSB0byBvdXIgb2ZmaWNpYWwgd2Vic2l0ZTogbHMt

```bash
base64 --decode <<< 'Q2QnT29oUNW0wtWqySDbw2UhvRIkTRrby2Qdx2g0UOjbwCHoTRrpw3E' | xxd
0000000: 4364 274f 6f68 50d5 b4c2 d5aa c920 dbc3  Cd'OohP...... ..
0000010: 6521 bd12 244d 1adb cb64 1dc7 6834 50e8  e!..$M...d..h4P.
0000020: dbc0 21e8 4d1a e9                        ..!.M..
```

**Expected:** $ for i in {0..52}; do python rot.py $i 'Q2QnT29oUNW0wtWqySDbw2UhvRIkTRrby2Qdx2g0UOjbwCHoTRrpw3E'; done
Q2QnT29oUNW0wtWqySDbw2UhvRIkTRrby2Qdx2g0UOjbwCHoTRrpw3E
Q2QnT29oUNW0wtWqySDbw2UhvRIkTRrby2Qdx2g0UOjbwCHoTRrpw3E
Q2QnT29oUNW0wtWqySDbw2UhvRIkTRrby2Qdx2g0UOjbwCHoTRrpw3E
[...]
Q2QmT29nUNW0vsWpxSDav2UguRIjTRqax2Qcw2f0UOiavCHnTRqov3E
P2PnS29oTMV0wtVqyRCbw2ThvQHkSQrby2Pdx2g0TNjbwBGoSQrpw3D
Q2QnT29oUNW0wtWqySDbw2UhvRIkTRrby2Qdx2g0UOjbwCHoTRrpw3E

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `secuinside-ctf-prequal-2014/mic-check/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/secuinside-ctf-prequal-2014/mic-check/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
