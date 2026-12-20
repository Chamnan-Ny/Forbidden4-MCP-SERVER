# SUDO MAKE ME A SANDWICH

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A5552DD9835CFC60`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2026/General_Skills/SUDO_MAKE_ME_A_SANDWICH.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/SUDO_MAKE_ME_A_SANDWICH.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/735

## Concept

Challenge link: https://learn.cylabacademy.org/library/735

## Objective

Reproduce the documented solution for SUDO MAKE ME A SANDWICH and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Get the flag

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/735

**Expected:** Level: Easy
Tags: General Skills, picoCTF 2026
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Yahaya Meddy

Description:
Can you read the flag? I think you can!

ssh -p 14012 ctf-player@chatelaine.cylabacademy.net using password 98cb1be0

Hints:
1. What is sudo?
2. How do you know what permission you have?

### exploitation: Solution

We start by connecting with SSH. We can see that there is a flag.txt file but it's only readable by root. But we can run commands as another user with the sudo command. To see what commands we can run, we can list them with sudo -l: Ah, we can run emacs as all users (including root) without any password.

```bash
ctf-player@challenge:~$ cat flag.txt
cat: flag.txt: Permission denied
ctf-player@challenge:~$
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/SUDO_MAKE_ME_A_SANDWICH]
└─$ ssh -p 14012 ctf-player@chatelaine.cylabacademy.net
The authenticity of host '[chatelaine.cylabacademy.net]:14012 ([{target_ip}]:14012)' can't be established.
ED25519 key fingerprint is SHA256:CizFACv90/ZG42XZjL2rD11H6dfp3lsCtzNCEnS/gr8.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes 
Warning: Permanently added '[chatelaine.cylabacademy.net]:14012' (ED25519) to the list of known hosts.
ctf-player@chatelaine.cylabacademy.net's password: 
<REDACTED_SECRET> to Ubuntu 24.04.4 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

This system has been minimized by removing packages and content that are
not required on a system that users do not log into.

To restore this content, you can run the 'unminimize' command.

The prog

### exploitation: Solution (command 2)

We start by connecting with SSH. We can see that there is a flag.txt file but it's only readable by root. But we can run commands as another user with the sudo command. To see what commands we can run, we can list them with sudo -l: Ah, we can run emacs as all users (including root) without any password.

```bash
ctf-player@challenge:~$ sudo -l
Matching Defaults entries for ctf-player on challenge:
    env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin, use_pty

User ctf-player may run the following commands on challenge:
    (ALL) NOPASSWD: /bin/emacs
ctf-player@challenge:~$
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/SUDO_MAKE_ME_A_SANDWICH]
└─$ ssh -p 14012 ctf-player@chatelaine.cylabacademy.net
The authenticity of host '[chatelaine.cylabacademy.net]:14012 ([{target_ip}]:14012)' can't be established.
ED25519 key fingerprint is SHA256:CizFACv90/ZG42XZjL2rD11H6dfp3lsCtzNCEnS/gr8.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes 
Warning: Permanently added '[chatelaine.cylabacademy.net]:14012' (ED25519) to the list of known hosts.
ctf-player@chatelaine.cylabacademy.net's password: 
<REDACTED_SECRET> to Ubuntu 24.04.4 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

This system has been minimized by removing packages and content that are
not required on a system that users do not log into.

To restore this content, you can run the 'unminimize' command.

The prog

### flag_recovery: Get the flag

To see the flag we open it with emacs using sudo: sudo /bin/emacs flag.txt Press Ctrl + X and Ctrl + C to quit emacs. For additional information, please see the references below.

**Expected:** File Edit Options Buffers Tools Text Help
academy{}

-UU-:%%-  F1  flag.txt       All   L1     (Text) ----------------------------------------------------------------------------------------------------------------------------------------------------------
For information about GNU Emacs and the GNU system, type C-h C-a.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2026/General_Skills/SUDO_MAKE_ME_A_SANDWICH.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/SUDO_MAKE_ME_A_SANDWICH.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
