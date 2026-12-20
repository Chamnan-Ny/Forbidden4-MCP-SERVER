# megaxord

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AAC8596AA3240D10`
> Repository: siunam321/CTF-Writeups
> Original path: BuckeyeCTF-2022/Crypto/megaxord/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Crypto/megaxord/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** BuckeyeCTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆ Some pesky wizard stole the article I was writing. I got it back, but it's all messed up now :( Hint: the wizard used the same magic on every character... Author: gsemaj Difficulty: Beginner

## Concept

Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆ Some pesky wizard stole the article I was writing. I got it back, but it's all messed up now :( Hint: the wizard used the same magic on every character... Author: gsemaj Difficulty: Beginner

## Objective

Reproduce the documented solution for megaxord and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

file, cyberchef

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: Hmm... As the challenge name suggested, this txt file has been XOR'ed! Now, we can upload this file to CyberChef to brute force to XOR keys: Looks like key 58 is the XOR key! Let's use that key to reverse back to plaintext! Found it! Flag:

Documented artifact:
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Crypto/megaxord]
└─# cat megaxord.txt 
7/=*x
96?=*+x1+x96x5=*1;96x=6,=*,9165=6,x96*96;01+=x:-14,x9*7-6*96;01+=x
                                                     -(=*x
                                                          =6,91v*71*+,x:!x
                                                                                 9:96x6,=*,9165=6,tx+=;76x1,+x>77,9?=x>*75x,0=x
                                                            -(=*x
                                                                 =6,91x,=4=.1+176x+=*1=+tx(*71*+,7/=*x

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: Hmm... As the challenge name suggested, this txt file has been XOR'ed! Now, we can upload this file to CyberChef to brute force to XOR keys: Looks like key 58 is the XOR key! Let's use that key to reverse back to plaintext! Found it! Flag:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `BuckeyeCTF-2022/Crypto/megaxord/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Crypto/megaxord/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
