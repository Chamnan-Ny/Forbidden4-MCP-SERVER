# 13

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8EF5D9119E7945AA`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Cryptography/13.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/13.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/144 There are several ways to solve this challenge and here are some of them.

## Concept

Challenge link: https://learn.cylabacademy.org/library/144 There are several ways to solve this challenge and here are some of them.

## Objective

Reproduce the documented solution for Mod 26 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Use a rot13 commandline tool in Linux
- Use the tr tool in Linux
- ROT13 Tool Solution
- Tr Tool Solution

## Tools

cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/62

**Expected:** Level: Easy
Tags: picoCTF 2019, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: ALEX FULTON/DANIEL TUNITIS

Description:
Cryptography can be easy, do you know what ROT13 is? 
<REDACTED_FLAG>

Hints:
1. This can be solved online if you don't want to do it by hand!

### analysis: Use a rot13 commandline tool in Linux

There are at least two sets of packages that contains prepacked rot13 tools: hxtools bsdgames Install them with either sudo apt install hxtools or sudo apt install bsdgames. The tool from hxtools installs as /usr/bin/rot13 and is a script that invokes the tr command more or less as described below. The tool from bsdgames installs as /usr/games/rot13 and calls the caesar tool (which is also included in the package) but with a rotation of 13. After one of these tools have been installed you can ru

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Cryptography/13]
└─$ echo '<REDACTED_FLAG>' | rot13
<REDACTED_FLAG>
```

### analysis: Use the tr tool in Linux

Alternatively, you can use the tr tool like this For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Cryptography/13]
└─$ echo '<REDACTED_FLAG>' | tr 'A-Za-z' 'N-ZA-Mn-za-m'
<REDACTED_FLAG>
```

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/144 There are several ways to solve this challenge and here are some of them.

**Expected:** Level: Easy
Points: 10
Tags: picoCTF 2021, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: PANDU

Description:
Cryptography can be easy, do you know what ROT13 is? 

<REDACTED_FLAG>

Hints:
1. This can be solved online if you don't want to do it by hand!

### exploitation: ROT13 Tool Solution

Alternatively, we can use a rot13 commandline tool in Linux. There are at least two sets of packages that contains prepacked rot13 tools: hxtools bsdgames Install them with either sudo apt install hxtools or sudo apt install bsdgames. The tool from hxtools installs as /usr/bin/rot13 and is a script that invokes the tr command more or less as described below. The tool from bsdgames installs as /usr/games/rot13 and calls the caesar tool (which is also included in the package) but with a rotation o

```bash
┌──(kali㉿kali)-[~]
└─$ echo "<REDACTED_FLAG>" | rot13
<REDACTED_FLAG>
```

### exploitation: Tr Tool Solution

Finally, we can use the tr tool to "manually" do the decoding For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[~]
└─$ echo "<REDACTED_FLAG>" | tr 'A-Za-z' 'N-ZA-Mn-za-m'
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Cryptography/13.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/13.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Cryptography/Mod_26.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
