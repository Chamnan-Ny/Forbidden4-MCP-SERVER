# Dachshund Attacks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37EBDC0BF394DAB1`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Cryptography/Dachshund_Attacks.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Cryptography/Dachshund_Attacks.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/159

## Concept

Challenge link: https://learn.cylabacademy.org/library/159

## Objective

Reproduce the documented solution for Dachshund Attacks and recover the flag.

## Prerequisites

- If you google for rsa attack small d you will get Wiener's attack as one of the top results. So let's aim for that. We connect to the site with netcat And after a few seconds we get: the public key exponent e the modulus number n and the cipher text c.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyse the setup
- Solve with RsaCtfTool

## Tools

netcat, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/159

**Expected:** Level: Medium
Points: 89
Tags: picoCTF 2021, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SARA

Description:
What if d is too small? 

Connect with nc mercury.picoctf.net 31133.

Hints:
1. What do you think about my pet? dachshund.jpg

### analysis: Analyse the setup

If you google for rsa attack small d you will get Wiener's attack as one of the top results. So let's aim for that. We connect to the site with netcat And after a few seconds we get: the public key exponent e the modulus number n and the cipher text c.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Cryptography/Dachshund_Attacks]
└─$ nc mercury.picoctf.net 31133
Welcome to my RSA challenge!
e: 65862150127320005037038509012840129209960004410045193759750417377985394915130368181368296052667342899940009485124918084970700806881035884433562195922295472534531712858333290106078343277760803756755670572802680742457324607562251776322670688513709708316127255727360794138423450486733791623208864139985319062709
n: 111635073775282992560436932279422927892718368430046642111054384451437430092958074900936053148330367695269807776075371257916124798239989868928144454138677744106085230203964004299426988568195532162795415192136353551001934000267406108446664822033910616982418163274796786325762783581040178897937780881123797331079
c: 49549647784920592050303228298573648607199952049322535252620035695093329607635490577905002304862913428592143243603580186617698394894233841091360060436848920174536652319109898564887300408227123623221892942454805819870355745462215546218568019618578258052103881221284377372054554879956764482279714539463062518411
```

### exploitation: Solve with RsaCtfTool

I used RsaCtfTool to solve this, but since I hadn't used it before I checked the arguments Then we run the wiener attack with the specified data we have from above And there we have the flag in UTF-8 format. For additional information, please see the references below.

**Expected:** ┌──(kali㉿kali)-[~/Tools/RsaCtfTool]
└─$ source bin/activate

┌──(RsaCtfTool)─(kali㉿kali)-[~/Tools/RsaCtfTool]
└─$ ./RsaCtfTool.py 

__________               _______________________________ __                .__   
\______   \ ___________  \_   ___ \__    ___/\_   _____//  |_  ____   ____ |  |  
 |       _//  ___/\__  \ /    \  \/ |    |    |    __) \   __\/  _ \ /  _ \|  |  
 |    |   \\\___ \  / __ \\     \____|    |    |     \   |  | (   |   )  |__
 |____|_  /____  >(____  /\______  /|____|    \___  /   |__|  \____/ \____/|____/
        \/     \/      \/        \/               \/                             
        

Disclaimer: this tool is meant for educational purposes, for those doing CTF's first try:

Learning the basis of RSA math, undrestand number theory, modular arithmetric, integer factorization, fundamental theorem of arithmetic.
Read the code in this repo to see what and how it does and how to improve it, send PR's.
Avoid copy-paste-run and at last run this tool (
...
┌──(RsaCtfTool)─(kali㉿kali)-[~/Tools/RsaCtfTool]
└─$ ./RsaCtfTool.py --attack wiener -e 65862150127320005037038509012840129209960004410045193759750417377985394915130368181368296052667342899940009

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Cryptography/Dachshund_Attacks.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Cryptography/Dachshund_Attacks.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
