# Super SSH

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13DC4451799A9BD6`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/General_Skills/Super_SSH.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/General_Skills/Super_SSH.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/424

## Concept

Challenge link: https://learn.cylabacademy.org/library/424

## Objective

Reproduce the documented solution for Super SSH and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

john

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/424

**Expected:** Level: Easy
Points: 25
Tags: picoCTF 2024, General Skills, shell, ssh, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: JEFFERY JOHN

Description:
Using a Secure Shell (SSH) is going to be pretty important.
Can you ssh as ctf-player to titan.picoctf.net at port 64614 to get the flag?

You'll also need the password 1ad5be0d. If asked, accept the fingerprint with yes.

If your device doesn't have a shell, you can use: https://webshell.picoctf.org
If you're not sure what a shell is, check out our Primer: https://primer.picoctf.com/#_the_shell

Hints:
1. https://linux.die.net/man/1/ssh
2. You can try logging in 'as' someone with @titan.picoctf.net
3. How could you specify the port?
4. Remember, passwords are hidden when typed into the shell

### exploitation: Solution

We connect with SSH like this: And there we have the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/General_Skills/Super_SSH]
└─$ ssh -p 50400 ctf-player@titan.picoctf.net
The authenticity of host '[titan.picoctf.net]:50400 ([{target_ip}]:50400)' can't be established.
ED25519 key fingerprint is SHA256:4S9EbTSSRZm32I+cdM5TyzthpQryv5kudRP9PIKT7XQ.
This host key is known by the following other names/addresses:
    ~/.ssh/known_hosts:94: [hashed name]
    ~/.ssh/known_hosts:95: [hashed name]
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[titan.picoctf.net]:50400' (ED25519) to the list of known hosts.
ctf-player@titan.picoctf.net's password:
<REDACTED_SECRET> ctf-player, here's your flag: <REDACTED_FLAG>
Connection to titan.picoctf.net closed.
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/General_Skills/Super_SSH.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/General_Skills/Super_SSH.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
