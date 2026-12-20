# noxtis CTF - 2019

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7854774ED2E5930`
> Repository: Dvd848/CTFs
> Original path: 2019_noxtis/README.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_noxtis/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** 2019 Noxtis
**Difficulty:** 

## Description

The CTF starts with the following link: https://drive.google.com/file/d/1wwZ4c9ri-JaVTdl8S2Ng8Fx8PqfbBoWr/view The link leads to a Google Drive file called I_challenge_you.zip. Let's try to unzip it: The file is not a legal zip file. Let's peek at the contents: It does have the PK signature resembling zip files, but the signature is not at the correct location (the beginning of the file). We can either try to fix the zip file, or just try our luck with binwalk: We got a Windows executable and a text file. Let's start from the text file: We have c, N and d - this looks like RSA. In order to decrypt an RSA message, we use the following formula: In Python, that translates to: That looks like half of a Google Drive address, let's try to find the other half in the executable. Even without diving too deep into the assembly, we can see that we should create a obi/wanAnshobi.txt file in order to

## Concept

The CTF starts with the following link: https://drive.google.com/file/d/1wwZ4c9ri-JaVTdl8S2Ng8Fx8PqfbBoWr/view The link leads to a Google Drive file called I_challenge_you.zip. Let's try to unzip it: The file is not a legal zip file. Let's peek at the contents: It does have the PK signature resembling zip files, but the signature is not at the correct location (the beginning of the file). We can either try to fix the zip file, or just try our luck with binwalk: We got a Windows executable and a text file. Let's start from the text file: We have c, N and d - this looks like RSA. In order to decrypt an RSA message, we use the following formula: In Python, that translates to: That looks like half of a Google Drive address, let's try to find the other half in the executable. Even without diving too deep into the assembly, we can see that we should create a obi/wanAnshobi.txt file in order to

## Objective

Reproduce the documented solution for noxtis CTF - 2019 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenges
- Challenges (command 2)
- Challenges (command 3)

## Tools

nmap, curl, netcat, python, pwntools, gdb, objdump, file, binwalk, tshark, radare2, audacity

## Phases

### analysis: Challenges

The CTF starts with the following link: https://drive.google.com/file/d/1wwZ4c9ri-JaVTdl8S2Ng8Fx8PqfbBoWr/view The link leads to a Google Drive file called I_challenge_you.zip. Let's try to unzip it: The file is not a legal zip file. Let's peek at the contents: It does have the PK signature resembling zip files, but the signature is not at the correct location (the beginning of the file). We can either try to fix the zip file, or just try our luck with binwalk: We got a Windows executable and a

```bash
root@kali:/media/sf_CTFs/noxtis# unzip I_challenge_you.zip
Archive:  I_challenge_you.zip
  End-of-central-directory signature not found.  Either this file is not
  a zipfile, or it constitutes one disk of a multi-part archive.  In the
  latter case the central directory and zipfile comment will be found on
  the last disk(s) of this archive.
note:  I_challenge_you.zip may be a plain executable, not an archive
unzip:  cannot find zipfile directory in one of I_challenge_you.zip or
        I_challenge_you.zip.zip, and cannot find I_challenge_you.zip.ZIP, period.
root@kali:/media/sf_CTFs/noxtis# file I_challenge_you.zip
I_challenge_you.zip: data
```

**Expected:** M ≡ C^d (mod n)
...
root@kali:/media/sf_CTFs/noxtis/_I_challenge_you.zip.extracted/I_challenge_you# r2 reversing.exe
 -- (gdb) ^D
[0x004014e0]> aaa
[x] Analyze all flags starting with sym. and entry0 (aa)
[x] Analyze function calls (aac)
[x] Analyze len bytes of instructions for references (aar)
[x] Constructing a function name for fcn.* and sym.func.* functions (aan)
[x] Type matching analysis for all functions (afta)
[x] Use -AA or aaaa to perform additional experimental analysis.
[0x004014e0]> afl
0x00401180   44 850  -> 809  sub.KERNEL32.dll_Sleep_180
0x004014e0    1 34           entry0
0x00401550    9 337          sym.main
0x004016a1   15 458          fcn.004016a1
0x0040186b   15 411          fcn.0040186b
0x00401a06    8 108          fcn.00401a06
0x00401b30   13 31   -> 150  fcn.00401b30
0x00401b60    1 3            fcn.00401b60
0x00401b70    6 214  -> 206  sub.KERNEL32.dll_GetSystemTimeAsFileTime_b70
0x00401e60    1 12   -> 18   fcn.00401e60
0x00401f70    1 3            fcn.00401f70
0x00401fa0   91 
...
Correct! There you go: ZT3N_E7QckP1RbX8ejU_0iOVX3jdkbc9/view
...
[*] Knocking on  1234
[*] Knocking on  1337
[*] Knocking on  7777
https://drive.google.com/file/d/10Uxdu7bNFzj

### analysis: Challenges (command 2)

The CTF starts with the following link: https://drive.google.com/file/d/1wwZ4c9ri-JaVTdl8S2Ng8Fx8PqfbBoWr/view The link leads to a Google Drive file called I_challenge_you.zip. Let's try to unzip it: The file is not a legal zip file. Let's peek at the contents: It does have the PK signature resembling zip files, but the signature is not at the correct location (the beginning of the file). We can either try to fix the zip file, or just try our luck with binwalk: We got a Windows executable and a

```bash
root@kali:/media/sf_CTFs/noxtis# xxd I_challenge_you.zip | head
00000000: 0000 0000 0a00 0000 0000 67b5 3e4e 0000  ..........g.>N..
00000010: 0000 0000 0000 0000 0000 1000 0000 495f  ..............I_
00000020: 6368 616c 6c65 6e67 655f 796f 752f 504b  challenge_you/PK
00000030: 0304 1400 0000 0800 cab9 3e4e cc4f 0cbc  ..........>N.O..
00000040: 651d 0000 2846 0000 1d00 0000 495f 6368  e...(F......I_ch
00000050: 616c 6c65 6e67 655f 796f 752f 7265 7665  allenge_you/reve
00000060: 7273 696e 672e 6578 65ed 7b7b 7853 d795  rsing.exe.{{xS..
00000070: ef96 2c19 616c 8e68 6cea 101c 4e5a 9bd8  ..,.al.hl...NZ..
00000080: 051c 8957 6cc0 a984 6572 9cc8 60c0 06ca  ...Wl...er..`...
00000090: cb96 65c9 7691 2521 1d81 c903 4c64 939c  ..e.v.%!....Ld..
```

**Expected:** M ≡ C^d (mod n)
...
root@kali:/media/sf_CTFs/noxtis/_I_challenge_you.zip.extracted/I_challenge_you# r2 reversing.exe
 -- (gdb) ^D
[0x004014e0]> aaa
[x] Analyze all flags starting with sym. and entry0 (aa)
[x] Analyze function calls (aac)
[x] Analyze len bytes of instructions for references (aar)
[x] Constructing a function name for fcn.* and sym.func.* functions (aan)
[x] Type matching analysis for all functions (afta)
[x] Use -AA or aaaa to perform additional experimental analysis.
[0x004014e0]> afl
0x00401180   44 850  -> 809  sub.KERNEL32.dll_Sleep_180
0x004014e0    1 34           entry0
0x00401550    9 337          sym.main
0x004016a1   15 458          fcn.004016a1
0x0040186b   15 411          fcn.0040186b
0x00401a06    8 108          fcn.00401a06
0x00401b30   13 31   -> 150  fcn.00401b30
0x00401b60    1 3            fcn.00401b60
0x00401b70    6 214  -> 206  sub.KERNEL32.dll_GetSystemTimeAsFileTime_b70
0x00401e60    1 12   -> 18   fcn.00401e60
0x00401f70    1 3            fcn.00401f70
0x00401fa0   91 
...
Correct! There you go: ZT3N_E7QckP1RbX8ejU_0iOVX3jdkbc9/view
...
[*] Knocking on  1234
[*] Knocking on  1337
[*] Knocking on  7777
https://drive.google.com/file/d/10Uxdu7bNFzj

### analysis: Challenges (command 3)

The CTF starts with the following link: https://drive.google.com/file/d/1wwZ4c9ri-JaVTdl8S2Ng8Fx8PqfbBoWr/view The link leads to a Google Drive file called I_challenge_you.zip. Let's try to unzip it: The file is not a legal zip file. Let's peek at the contents: It does have the PK signature resembling zip files, but the signature is not at the correct location (the beginning of the file). We can either try to fix the zip file, or just try our luck with binwalk: We got a Windows executable and a

```bash
root@kali:/media/sf_CTFs/noxtis# binwalk -e I_challenge_you.zip

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
46            0x2E            Zip archive data, at least v2.0 to extract, compressed size: 7525, uncompressed size: 17960, name: I_challenge_you/reversing.exe
7630          0x1DCE          Zip archive data, at least v2.0 to extract, compressed size: 480, uncompressed size: 935, name: I_challenge_you/rsa.txt
```

**Expected:** M ≡ C^d (mod n)
...
root@kali:/media/sf_CTFs/noxtis/_I_challenge_you.zip.extracted/I_challenge_you# r2 reversing.exe
 -- (gdb) ^D
[0x004014e0]> aaa
[x] Analyze all flags starting with sym. and entry0 (aa)
[x] Analyze function calls (aac)
[x] Analyze len bytes of instructions for references (aar)
[x] Constructing a function name for fcn.* and sym.func.* functions (aan)
[x] Type matching analysis for all functions (afta)
[x] Use -AA or aaaa to perform additional experimental analysis.
[0x004014e0]> afl
0x00401180   44 850  -> 809  sub.KERNEL32.dll_Sleep_180
0x004014e0    1 34           entry0
0x00401550    9 337          sym.main
0x004016a1   15 458          fcn.004016a1
0x0040186b   15 411          fcn.0040186b
0x00401a06    8 108          fcn.00401a06
0x00401b30   13 31   -> 150  fcn.00401b30
0x00401b60    1 3            fcn.00401b60
0x00401b70    6 214  -> 206  sub.KERNEL32.dll_GetSystemTimeAsFileTime_b70
0x00401e60    1 12   -> 18   fcn.00401e60
0x00401f70    1 3            fcn.00401f70
0x00401fa0   91 
...
Correct! There you go: ZT3N_E7QckP1RbX8ejU_0iOVX3jdkbc9/view
...
[*] Knocking on  1234
[*] Knocking on  1337
[*] Knocking on  7777
https://drive.google.com/file/d/10Uxdu7bNFzj

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_noxtis/README.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_noxtis/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
