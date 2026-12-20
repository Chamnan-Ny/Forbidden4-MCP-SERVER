# backdoor CTF 2015: LHC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E0E3718E5CB16DFF`
> Repository: ctfs/write-ups-2015
> Original path: backdoor-ctf-2015/misc/lhc/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/backdoor-ctf-2015/misc/lhc/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Backdoor CTF 2015
**Difficulty:** 

## Description

Category: Misc Points: 100 Author: Abhay Bir Singh Rana Difficulty: Medium Solves: 81 Description: The flag is in the middle of this dataset kindly provided to us by the Large Hadron Collider.

## Concept

Category: Misc Points: 100 Author: Abhay Bir Singh Rana Difficulty: Medium Solves: 81 Description: The flag is in the middle of this dataset kindly provided to us by the Large Hadron Collider.

## Objective

Reproduce the documented solution for backdoor CTF 2015: LHC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

curl, wget, file

## Phases

### analysis: Write-up

by polym We are told to download a big file (2.0T according to wget https://lhc-cdn.herokuapp.com/data.txt) and that we receive the flag in the middle of the big file. The solution is not to download the whole file but to begin at a specific offset using e.g. the ranges option of curl: To get the correct Content-Range and Content-Length tags, we download the last byte of the file: headers.html We see some weird tags that make us suggest that we have to begin at the index 2200000000000/2-32 = 109

```bash
curl -I https://lhc-cdn.herokuapp.com/data.txt -r -1 > headers.html
```

**Expected:** we see that the actual ranges are 1099999999952-1100000000049: The flag won't be printed here, since this CTF is a long lived one.

### analysis: Write-up (command 2)

by polym We are told to download a big file (2.0T according to wget https://lhc-cdn.herokuapp.com/data.txt) and that we receive the flag in the middle of the big file. The solution is not to download the whole file but to begin at a specific offset using e.g. the ranges option of curl: To get the correct Content-Range and Content-Length tags, we download the last byte of the file: headers.html We see some weird tags that make us suggest that we have to begin at the index 2200000000000/2-32 = 109

```bash
curl -r 1099999999968-1100000000032 https://lhc-cdn.herokuapp.com/data.txt
 flag is: bf[...]
```

**Expected:** we see that the actual ranges are 1099999999952-1100000000049: The flag won't be printed here, since this CTF is a long lived one.

### analysis: Write-up (command 3)

by polym We are told to download a big file (2.0T according to wget https://lhc-cdn.herokuapp.com/data.txt) and that we receive the flag in the middle of the big file. The solution is not to download the whole file but to begin at a specific offset using e.g. the ranges option of curl: To get the correct Content-Range and Content-Length tags, we download the last byte of the file: headers.html We see some weird tags that make us suggest that we have to begin at the index 2200000000000/2-32 = 109

```bash
curl -r 1099999999952-1100000000049 https://lhc-cdn.herokuapp.com/data.txt
            The flag is: bf[...]
```

**Expected:** we see that the actual ranges are 1099999999952-1100000000049: The flag won't be printed here, since this CTF is a long lived one.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `backdoor-ctf-2015/misc/lhc/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/backdoor-ctf-2015/misc/lhc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
