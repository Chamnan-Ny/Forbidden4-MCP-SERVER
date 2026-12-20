# caesar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DDF0B64C9515292`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Cryptography/caesar.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/caesar.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/64

## Concept

Challenge link: https://learn.cylabacademy.org/library/64

## Objective

Reproduce the documented solution for caesar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Use a caesar commandline tool in Linux

## Tools

cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/64

**Expected:** Level: Medium
Tags: picoCTF 2019, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SANJAY C/DANIEL TUNITIS

Description:
Decrypt this message.

Hints:
1. caesar cipher tutorial

### exploitation: Solution

If we look at the ciphertext we can see that it is only partially encrypted. Only the parts within '{' and '}' are encrypted. There are several ways to solve this challenge and here are two of them.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Cryptography/Caesar]
└─$ cat ciphertext
<REDACTED_FLAG>
```

### analysis: Use a caesar commandline tool in Linux

The bsdgames package contains a caesar commandline tool we can use to solve this. Install the package with sudo apt install bsdgames. Then we can brute force the solution like this Again, to get the complete flag you need to add '<REDACTED_FLAG>' to the decrypted data. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Cryptography/Caesar]
└─$ for i in $(seq 1 25); do echo -n "$i: "; echo 'tifjjzexkyvilsztfehnahooda' | caesar $i; done
1: ujgkkafylzwjmtaugfiobippeb
2: vkhllbgzmaxknubvhgjpcjqqfc
3: wlimmchanbylovcwihkqdkrrgd
4: xmjnndiboczmpwdxjilrelsshe
5: ynkooejcpdanqxeykjmsfmttif
6: zolppfkdqeboryfzlkntgnuujg
7: apmqqglerfcpszgamlouhovvkh
8: bqnrrhmfsgdqtahbnmpvipwwli
9: crossingtherubiconqwjqxxmj                         <--- Correct rotation
10: dspttjohuifsvcjdporxkryynk
11: etquukpivjgtwdkeqpsylszzol
12: furvvlqjwkhuxelfrqtzmtaapm
13: gvswwmrkxlivyfmgsruanubbqn
14: hwtxxnslymjwzgnhtsvbovccro
15: ixuyyotmznkxahoiutwcpwddsp
16: jyvzzpunaolybipjvuxdqxeetq
17: kzwaaqvobpmzcjqkwvyeryffur
18: laxbbrwpcqnadkrlxwzfszggvs
19: mbyccsxqdrobelsmyxagtahhwt
20: nczddtyrespcfmtnzybhubiixu
21: odaeeuzsftqdgnuoazcivcjjyv
22: pebffvatgurehovpbadjwdkkzw
23: qfcggwbuhvsfipwqcbekxellax
24: rgdhhxcviwtgjqxrdcflyfmmby
25: sheiiydwjxuhkrysedgmzgnncz
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Cryptography/caesar.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/caesar.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
