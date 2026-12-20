# Piece by Piece

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F31EC54417D6F4D`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2026/General_Skills/Piece_by_Piece.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/Piece_by_Piece.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/740

## Concept

Challenge link: https://learn.cylabacademy.org/library/740

## Objective

Reproduce the documented solution for Piece by Piece and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Create and unpack the zip file
- Get the flag

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/740

**Expected:** Level: Easy
Tags: General Skills, picoCTF 2026
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Yahaya Meddy

Description:
After logging in, you will find multiple file parts in your home directory. 
These parts need to be combined and extracted to reveal the flag.

SSH to chatelaine.cylabacademy.net:40366 and login as ctf-player with password d137d16e.

Hints:

### exploitation: Solution

We start by connecting with SSH. We have a number of flag(?) parts and some instructions.

```bash
ctf-player@academy-chall$ cat instructions.txt
Hint:

- The flag is split into multiple parts as a zipped file.
- Use Linux commands to combine the parts into one file.
- The zip file is password protected. Use this "supersecret" password to extract the zip file.
- After unzipping, check the extracted text file for the flag.

ctf-player@academy-chall$
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Piece_by_Piece]
└─$ ssh ctf-player@chatelaine.cylabacademy.net -p 40366
The authenticity of host '[chatelaine.cylabacademy.net]:40366 ([{target_ip}]:40366)' can't be established.
ED25519 key fingerprint is SHA256:wA7PfZ3HBheVJW53Vy8120QYomN6JJqxg1En7ItEphE.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[chatelaine.cylabacademy.net]:40366' (ED25519) to the list of known hosts.
ctf-player@chatelaine.cylabacademy.net's password: 
<REDACTED_SECRET> to Ubuntu 24.04.4 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

This system has been minimized by removing packages and content that are
not required on a system that users do not log into.

To restore this content, you can run the 'unminimize' command.

The programs inclu

### analysis: Create and unpack the zip file

We need to re-create the Zip-file and unpack it.

**Expected:** ctf-player@academy-chall$ cat part_* > flag_file.zip
ctf-player@academy-chall$ unzip flag_file.zip
Archive:  flag_file.zip
[flag_file.zip] flag.txt password: 
 <REDACTED_SECRET> flag.txt                
ctf-player@academy-chall$

### flag_recovery: Get the flag

Now we can just cat the flag. For additional information, please see the references below.

```bash
ctf-player@academy-chall$ cat flag.txt
academy{}ctf-player@academy-chall$
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2026/General_Skills/Piece_by_Piece.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/Piece_by_Piece.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
