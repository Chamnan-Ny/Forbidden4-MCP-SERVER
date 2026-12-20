# Magikarp Ground Mission

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-87A6436501554F4D`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/General_Skills/Magikarp_Ground_Mission.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/General_Skills/Magikarp_Ground_Mission.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/189

## Concept

Challenge link: https://learn.cylabacademy.org/library/189

## Objective

Challenge information Solution References

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Connect to the server
- Getting the first part of the flag
- Getting the middle part of the flag

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/189

**Expected:** Level: Easy
Points: 30
Tags: picoCTF 2021, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SYREAL

Description:
Do you know how to move between directories and read files in the shell? 

Start the container, `ssh` to it, and then `ls` once connected to begin. 

Login via `ssh` as `ctf-player` with the password, `abcba9f7`
 
Hints:
1. Finding a cheatsheet for bash would be really helpful!

### analysis: Connect to the server

Let's connect to the server with SSH And check for files Ah, the first part of the flag.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/General_Skills/Magikarp_Ground_Mission]
└─$ ssh ctf-player@venus.picoctf.net -p 52792
The authenticity of host '[venus.picoctf.net]:52792 ([{target_ip}]:52792)' can't be established.
ED25519 key fingerprint is SHA256:P1f6h95BrSVnJbm2AKhphfHHGEyAeThib/rN/AwKs24.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[venus.picoctf.net]:52792' (ED25519) to the list of known hosts.
ctf-player@venus.picoctf.net's password:
<REDACTED_SECRET> to Ubuntu 18.04.5 LTS (GNU/Linux 5.4.0-1041-aws x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage
This system has been minimized by removing packages and content that are
not required on a system that users do not log into.

To restore this content, you can run the 'unminimize' command.

The programs included with the Ubuntu system are free software;
the exact distribution terms for each program are described in the
individual files in /usr/share/doc/*/copyright.

Ubuntu comes with ABSOLUTELY NO WARRANTY, to the extent permitted by
applicable law.
```

**Expected:** ctf-player@pico-chall$ ls -la
total 16
drwxr-xr-x 1 ctf-player ctf-player 4096 Mar 16  2021 .
drwxr-xr-x 1 ctf-player ctf-player 4096 Aug 13 16:24 ..
-rw-r--r-- 1 ctf-player ctf-player   14 Mar 16  2021 1of3.flag.txt
-rw-r--r-- 1 ctf-player ctf-player   56 Mar 16  2021 instructions-to-2of3.txt

### flag_recovery: Getting the first part of the flag

Let's accumulate all the flag parts in a new file /tmp/full_flag.txt Then we follow the instructions for the middle part of the flag

```bash
ctf-player@pico-chall$ cat 1of3.flag.txt > /tmp/full_flag.txt
```

**Expected:** ctf-player@pico-chall$ cat instructions-to-2of3.txt 
Next, go to the root of all things, more succinctly `/`

ctf-player@pico-chall$ cd /

ctf-player@pico-chall$ ls -la
total 92
drwxr-xr-x   1 root root 4096 Aug 13 16:22 .
drwxr-xr-x   1 root root 4096 Aug 13 16:22 ..
-rwxr-xr-x   1 root root    0 Aug 13 16:22 .dockerenv
-rw-r--r--   1 root root   17 Mar 16  2021 2of3.flag.txt
drwxr-xr-x   1 root root 4096 Mar 16  2021 bin
drwxr-xr-x   2 root root 4096 Apr 24  2018 boot
drwxr-xr-x   5 root root  340 Aug 13 16:22 dev
drwxr-xr-x   1 root root 4096 Aug 13 16:22 etc
drwxr-xr-x   1 root root 4096 Mar 16  2021 home
-rw-r--r--   1 root root   51 Mar 16  2021 instructions-to-3of3.txt
drwxr-xr-x   1 root root 4096 Mar 16  2021 lib
drwxr-xr-x   2 root root 4096 Feb 22  2021 lib64
drwxr-xr-x   2 root root 4096 Feb 22  2021 media
drwxr-xr-x   2 root root 4096 Feb 22  2021 mnt
drwxr-xr-x   1 root root 4096 Mar 16  2021 opt
dr-xr-xr-x 186 root root    0 Aug 13 16:22 proc
drwx------   2 root root 409

### flag_recovery: Getting the middle part of the flag

Lets append the middle part to our full_flag.txt file Next we follow the instructions for the middle part of the flag

```bash
ctf-player@pico-chall$ cat 2of3.flag.txt >> /tmp/full_flag.txt
```

**Expected:** ctf-player@pico-chall$ cat instructions-to-3of3.txt 
Lastly, ctf-player, go home... more succinctly `~`

ctf-player@pico-chall$ cd ~

ctf-player@pico-chall$ ls -la
total 32
drwxr-xr-x 1 ctf-player ctf-player 4096 Aug 13 16:24 .
drwxr-xr-x 1 root       root       4096 Mar 16  2021 ..
drwx------ 2 ctf-player ctf-player 4096 Aug 13 16:24 .cache
-rw-r--r-- 1 ctf-player ctf-player   80 Mar 16  2021 .profile
drw------- 1 ctf-player ctf-player 4096 Mar 16  2021 .ssh
-rw-r--r-- 1 ctf-player ctf-player   10 Mar 16  2021 3of3.flag.txt
drwxr-xr-x 1 ctf-player ctf-player 4096 Mar 16  2021 drop-in

### flag_recovery: Getting the last part of the flag

Let's append the last part of the flag and then view the full flag Ah, how annoying. There were newlines in the flag files. Let's remove them with tr For additional information, please see the references below.

```bash
ctf-player@pico-chall$ cat 3of3.flag.txt >> /tmp/full_flag.txt
ctf-player@pico-chall$ cat /tmp/full_flag.txt
<REDACTED_FLAG>
```

### flag_recovery: Getting the last part of the flag (command 2)

Let's append the last part of the flag and then view the full flag Ah, how annoying. There were newlines in the flag files. Let's remove them with tr For additional information, please see the references below.

```bash
ctf-player@pico-chall$ cat /tmp/full_flag.txt | tr -d '\n'
<REDACTED_FLAG>ctf-player@pico-chall$
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/General_Skills/Magikarp_Ground_Mission.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/General_Skills/Magikarp_Ground_Mission.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
