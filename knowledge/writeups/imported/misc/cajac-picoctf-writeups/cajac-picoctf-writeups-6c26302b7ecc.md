# Permissions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-898F90D779E42CB0`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/General_Skills/Permissions.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/General_Skills/Permissions.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/363

## Concept

Challenge link: https://learn.cylabacademy.org/library/363

## Objective

Challenge information The likely intended solution An alternative solution References

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- The likely intended solution
- An alternative solution

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/363

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2023, General Skills, vim
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: GEOFFREY NJOGU

Description:
Can you read files in the root file?

The system admin has provisioned an account for you on the main server:
ssh -p 59219 picoplayer@saturn.picoctf.net
Password: <REDACTED_SECRET>

Can you login and read the root file?

Hints:
1. What permissions do you have?

### exploitation: The likely intended solution

When the description says read the 'root file' I think they rather meant the /root directory! We start by connecting to the server with SSH Let's change directory and look for the /root directory. We can see that it is a directory rather than a file and that the only user that have permissions to read the directory is the root user. So what can we do to escalate our privileges? Let's check what commands we can run as root via sudo. This is done with sudo -l. Ah, all users can run the vi text edi

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/General_Skills/Permissions]
└─$ ssh -p 59219 picoplayer@saturn.picoctf.net
The authenticity of host '[saturn.picoctf.net]:59219 ([{target_ip}]:59219)' can't be established.
ED25519 key fingerprint is SHA256:Km7la74G7/fztU37KiXuMDlWhxowKKAxA3TjvWy1Y0o.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[saturn.picoctf.net]:59219' (ED25519) to the list of known hosts.
picoplayer@saturn.picoctf.net's password:
<REDACTED_SECRET> to Ubuntu 20.04.5 LTS (GNU/Linux 5.19.0-1024-aws x86_64)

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

picoplayer@challenge:~$
```

**Expected:** picoplayer@challenge:~$ cd /
picoplayer@challenge:/$ ls -la
total 0
drwxr-xr-x    1 root   root     51 Jul 26 12:00 .
drwxr-xr-x    1 root   root     51 Jul 26 12:00 ..
-rwxr-xr-x    1 root   root      0 Jul 26 12:00 .dockerenv
lrwxrwxrwx    1 root   root      7 Mar  8 02:05 bin -> usr/bin
drwxr-xr-x    2 root   root      6 Apr 15  2020 boot
drwxr-xr-x    1 root   root     21 Mar 16 02:29 challenge
drwxr-xr-x    5 root   root    340 Jul 26 12:00 dev
drwxr-xr-x    1 root   root     66 Jul 26 12:00 etc
drwxr-xr-x    1 root   root     24 Mar 16 02:29 home
lrwxrwxrwx    1 root   root      7 Mar  8 02:05 lib -> usr/lib
lrwxrwxrwx    1 root   root      9 Mar  8 02:05 lib32 -> usr/lib32
lrwxrwxrwx    1 root   root      9 Mar  8 02:05 lib64 -> usr/lib64
lrwxrwxrwx    1 root   root     10 Mar  8 02:05 libx32 -> usr/libx32
drwxr-xr-x    2 root   root      6 Mar  8 02:06 media
drwxr-xr-x    2 root   root      6 Mar  8 02:06 mnt
drwxr-xr-x    2 root   root      6 Mar  8 02:06 opt
dr-xr-xr-x 2247 n
...
picoplayer@challenge:/$ sudo -l
[sudo] password for picoplayer: 
Matching Defaults entries for picoplayer on challenge:
    env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/

### exploitation: An alternative solution

When I looked through the file and directory listing in / I also noticed that there is a directory called challenge. It's readable for all users so let's check that out Let's cat the file to view its contents. And voilà there is the flag in another way! For additional information, please see the references below.

**Expected:** picoplayer@challenge:/$ ls -la
total 0
drwxr-xr-x    1 root   root     51 Jul 26 12:00 .
drwxr-xr-x    1 root   root     51 Jul 26 12:00 ..
-rwxr-xr-x    1 root   root      0 Jul 26 12:00 .dockerenv
lrwxrwxrwx    1 root   root      7 Mar  8 02:05 bin -> usr/bin
drwxr-xr-x    2 root   root      6 Apr 15  2020 boot
drwxr-xr-x    1 root   root     21 Mar 16 02:29 challenge              usr/lib
lrwxrwxrwx    1 root   root      9 Mar  8 02:05 lib32 -> usr/lib32
lrwxrwxrwx    1 root   root      9 Mar  8 02:05 lib64 -> usr/lib64
lrwxrwxrwx    1 root   root     10 Mar  8 02:05 libx32 -> usr/libx32
drwxr-xr-x    2 root   root      6 Mar  8 02:06 media
drwxr-xr-x    2 root   root      6 Mar  8 02:06 mnt
drwxr-xr-x    2 root   root      6 Mar  8 02:06 opt
dr-xr-xr-x 2247 nob
...
picoplayer@challenge:/$ cd challenge/
picoplayer@challenge:/challenge$ ls -la
total 4
drwxr-xr-x 1 root root 21 Mar 16 02:29 .
drwxr-xr-x 1 root root 51 Jul 19 06:06 ..
-rw-r--r-- 1 root root 98

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/General_Skills/Permissions.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/General_Skills/Permissions.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
