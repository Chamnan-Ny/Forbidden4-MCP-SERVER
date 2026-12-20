# HITCON QUALS CTF 2015: Piranha Gun

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9040D405A9733962`
> Repository: ctfs/write-ups-2015
> Original path: hitcon-ctf-quals-2015/stego/piranha-gun/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hitcon-ctf-quals-2015/stego/piranha-gun/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Hitcon CTF Quals 2015
**Difficulty:** 

## Description

by polym This writeup is based on a writeup by Nandy Narwhals. Connecting to the server, we get a shell as root. ls does give us a README: Inside the /proc/mounts file, we see a mounted device named chest that we can unmount to reveal a hidden file in /chest/: The key is <REDACTED_FLAG>.

## Concept

by polym This writeup is based on a writeup by Nandy Narwhals. Connecting to the server, we get a shell as root. ls does give us a README: Inside the /proc/mounts file, we see a mounted device named chest that we can unmount to reveal a hidden file in /chest/: The key is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for HITCON QUALS CTF 2015: Piranha Gun and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

netcat, file

## Phases

### analysis: Write-up

by polym This writeup is based on a writeup by Nandy Narwhals. Connecting to the server, we get a shell as root. ls does give us a README: Inside the /proc/mounts file, we see a mounted device named chest that we can unmount to reveal a hidden file in /chest/: The key is <REDACTED_FLAG>.

```bash
ls
ls
README
cat README
The Piranha Gun can be found in "jungle.chest".
```

**Expected:** we see a mounted device named chest that we can unmount to reveal a hidden file in /chest/: The key is <REDACTED_FLAG>.

### analysis: Write-up (command 2)

by polym This writeup is based on a writeup by Nandy Narwhals. Connecting to the server, we get a shell as root. ls does give us a README: Inside the /proc/mounts file, we see a mounted device named chest that we can unmount to reveal a hidden file in /chest/: The key is <REDACTED_FLAG>.

```bash
ls -la /chest
ls -la /chest
drwxr-xr-x  2 nobody nogroup 4096 Oct 16 13:31 .
drwxr-xr-x 23 nobody nogroup 4096 Oct 16 13:29 ..
cat /proc/mounts | grep chest
cat /proc/mounts | grep chest
/dev/disk/by-uuid/2ed4c374-2ddb-4a75-af24-98df753dbf6d /chest ext4 rw,relatime,discard,data=ordered 0 0
umount /chest
ls -la /chest
ls -la /chest
total 12
drwxr-xr-x  2 nobody nogroup 4096 Oct 16 13:31 .
drwxr-xr-x 23 nobody nogroup 4096 Oct 16 13:29 ..
-rw-r--r--  1 nobody nogroup   42 Oct 16 13:08 jungle.chest
cat /chest/jungle.chest
cat /chest/jungle.chest
<REDACTED_FLAG>
```

**Expected:** we see a mounted device named chest that we can unmount to reveal a hidden file in /chest/: The key is <REDACTED_FLAG>.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `hitcon-ctf-quals-2015/stego/piranha-gun/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hitcon-ctf-quals-2015/stego/piranha-gun/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
