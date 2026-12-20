# MY GIT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-500E9043C000BAE4`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2026/General_Skills/MY_GIT.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/MY_GIT.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/764

## Concept

Challenge link: https://learn.cylabacademy.org/library/764

## Objective

Reproduce the documented solution for MY GIT and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Get the flag

## Tools

file, git

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/764

**Expected:** Level: Easy
Tags: General Skills, picoCTF 2026
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Darkraicg492

Description:
I have built my own Git server with my own rules!
git clone ssh://git@chatelaine.cylabacademy.net:38481/git/challenge.git

Here's the password: <REDACTED_SECRET>

Check the README to get your flag!

Hints:
1. How do you specify your Git username and email?

### exploitation: Solution

We start by cloning the repository as shown in the description. We need to setup our name and email in a specific way to get the flag. Now we can create an empty flag.txt file, add and commit it.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF_2026/General_Skills/MY_GIT/challenge]
└─$ git config --global user.name "root"

┌──(kali㉿kali)-[/mnt/…/picoCTF_2026/General_Skills/MY_GIT/challenge]
└─$ git config --global user.email root@academy
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/MY_GIT]
└─$ git clone ssh://git@chatelaine.cylabacademy.net:38481/git/challenge.git
Cloning into 'challenge'...
The authenticity of host '[chatelaine.cylabacademy.net]:38481 ([{target_ip}]:38481)' can't be established.
ED25519 key fingerprint is SHA256:1odBG5QS6s8zkw/oWmi0D5GNF7TlseIjzjR/3WUihM4.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[chatelaine.cylabacademy.net]:38481' (ED25519) to the list of known hosts.
git@chatelaine.cylabacademy.net's password: 
<REDACTED_SECRET> Enumerating objects: 3, done.
remote: Counting objects: 100% (3/3), done.
remote: Compressing objects: 100% (2/2), done.
remote: Total 3 (delta 0), reused 0 (delta 0), pack-reused 0
Receiving objects: 100% (3/3), done.

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/MY_GIT]
└─$ ls
challenge

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/MY_GIT
...
┌──(kali㉿kali)-[/mnt/…/picoCTF_2026/General_Skills/MY_GIT/challenge]
└─$ touch flag.txt

┌──(kali㉿kali)-[/mnt/…/picoCTF_2026/General_Skills/MY_GIT/challenge]
└─$ git add flag.txt 

┌──(ka

### flag_recovery: Get the flag

Finally, when we push the changes we get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF_2026/General_Skills/MY_GIT/challenge]
└─$ git push
git@xebec.cylabacademy.net's password:
<REDACTED_SECRET> objects: 4, done.
Counting objects: 100% (4/4), done.
Delta compression using up to 8 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (3/3), 265 bytes | 24.00 KiB/s, done.
Total 3 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Author matched and flag.txt found in commit...
remote: Congratulations! You have successfully impersonated the root user
remote: Here's your flag: academy{}
To ssh://xebec.cylabacademy.net:38481/git/challenge.git
   0afb83e..6e3ca66  master -> master
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2026/General_Skills/MY_GIT.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/MY_GIT.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
