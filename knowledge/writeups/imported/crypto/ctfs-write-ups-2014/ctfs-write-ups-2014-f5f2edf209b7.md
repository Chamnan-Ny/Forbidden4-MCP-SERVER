# tinyCTF 2014: Safer than rot13

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0A19A513E6A9550F`
> Repository: ctfs/write-ups-2014
> Original path: tinyctf-2014/safer-than-rot13/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/safer-than-rot13/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Tinyctf 2014
**Difficulty:** 

## Description

Let’s extract the provided cry100.zip file: The extracted cry100 file is a text document: It contains the following ciphertext: This string is encoded using a substitution cipher. Specifically, it is a cryptogram, a cipher in which each letter is replaced by some other letter. One way to identify a substitution cipher is to run character frequency analysis on the ciphertext. Using a cryptogram solver like quipqiup.com (and assuming that the cleartext is in English) reveals that the key is AXJHGTDSYUZIRCVBPMFNWQEKOL. The cleartext is: The flag is <REDACTED_FLAG>.

## Concept

Let’s extract the provided cry100.zip file: The extracted cry100 file is a text document: It contains the following ciphertext: This string is encoded using a substitution cipher. Specifically, it is a cryptogram, a cipher in which each letter is replaced by some other letter. One way to identify a substitution cipher is to run character frequency analysis on the ciphertext. Using a cryptogram solver like quipqiup.com (and assuming that the cleartext is in English) reveals that the key is AXJHGTDSYUZIRCVBPMFNWQEKOL. The cleartext is: The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for tinyCTF 2014: Safer than rot13 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file

## Phases

### analysis: Write-up

Let’s extract the provided cry100.zip file: The extracted cry100 file is a text document: It contains the following ciphertext: This string is encoded using a substitution cipher. Specifically, it is a cryptogram, a cipher in which each letter is replaced by some other letter. One way to identify a substitution cipher is to run character frequency analysis on the ciphertext. Using a cryptogram solver like quipqiup.com (and assuming that the cleartext is in English) reveals that the key is AXJHGT

```bash
unzip cry100.zip
Archive:  cry100.zip
  inflating: cry100
```

**Expected:** reveals that the key is AXJHGTDSYUZIRCVBPMFNWQEKOL.

### analysis: Write-up (command 2)

Let’s extract the provided cry100.zip file: The extracted cry100 file is a text document: It contains the following ciphertext: This string is encoded using a substitution cipher. Specifically, it is a cryptogram, a cipher in which each letter is replaced by some other letter. One way to identify a substitution cipher is to run character frequency analysis on the ciphertext. Using a cryptogram solver like quipqiup.com (and assuming that the cleartext is in English) reveals that the key is AXJHGT

```bash
file cry100
cry100: ASCII text, with CRLF line terminators
```

**Expected:** reveals that the key is AXJHGTDSYUZIRCVBPMFNWQEKOL.

### analysis: Write-up (command 3)

Let’s extract the provided cry100.zip file: The extracted cry100 file is a text document: It contains the following ciphertext: This string is encoded using a substitution cipher. Specifically, it is a cryptogram, a cipher in which each letter is replaced by some other letter. One way to identify a substitution cipher is to run character frequency analysis on the ciphertext. Using a cryptogram solver like quipqiup.com (and assuming that the cleartext is in English) reveals that the key is AXJHGT

Documented artifact:
XMVZGC RGC AMG RVMG HGFGMQYCD VT VWM BYNO, NSVWDS NSGO RAO XG UWFN AF
HACDGMVWF. AIRVFN AII AMG JVRRVC-XVMC, FYRBIG TVIZ ESV SAH CGQGM XGGC
RVMG NSAC A RYIG TMVR NSG SVWFG ESGMG NSGO EGMG XVMC WCNYI NSG HAO
FVRG IVMH JARG MVWCH NV NAZG NSGR VTT NV EAM. OVWM TIAD YF "CV NSYF
YF CVN JMOBNV RO HGAM", YC IVEGMJAFG, EYNS WCHGMFJVMGF YCFNGAH VT
FBAJGF, FWMMVWCHGH XO NSG WFWAI "TIAD" NAD ACH JWMIO XMAJGF. GCUVO.

**Expected:** reveals that the key is AXJHGTDSYUZIRCVBPMFNWQEKOL.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `tinyctf-2014/safer-than-rot13/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/safer-than-rot13/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
