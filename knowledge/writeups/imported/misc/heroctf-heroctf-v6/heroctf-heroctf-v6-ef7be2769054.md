# Moo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9634ACA46F00D9CC`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Misc/Moo/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Misc/Moo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

Just read the flag, it's all there. Credentials: user:password Deploy on deploy.heroctf.fr Format : <REDACTED_FLAG> Author : Log_s

## Concept

Just read the flag, it's all there. Credentials: user:password Deploy on deploy.heroctf.fr Format : <REDACTED_FLAG> Author : Log_s

## Objective

Reproduce the documented solution for Moo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up
- Write Up (command 2)
- Write Up (command 3)

## Tools

file

## Phases

### analysis: Write Up

We are welcomed by this nice cow: However, we seem to be in a restricted shell: Normal commands don't seem to work, except for ls: We are not allowed a lot. Vim seems to be a good way to escape, but after some testing you can notice that it's pretty restricted too. The challenge name and the the welcome banner are hints toward the use of cowsay. Also, it's one of the few programs allowed. GTFOBins says that we can escape the restricted shell with cowsay: Redirection is not allowed: However vim i

Documented artifact:
______________________________________________________
/ Welcome dear CTF player! You can read the flag with: \
\ /bin/sudo /bin/cat /flag.txt                         /
 ------------------------------------------------------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||

**Expected:** we seem to be in a restricted shell: Normal commands don't seem to work, except for ls: We are not allowed a lot.

### analysis: Write Up (command 2)

We are welcomed by this nice cow: However, we seem to be in a restricted shell: Normal commands don't seem to work, except for ls: We are not allowed a lot. Vim seems to be a good way to escape, but after some testing you can notice that it's pretty restricted too. The challenge name and the the welcome banner are hints toward the use of cowsay. Also, it's one of the few programs allowed. GTFOBins says that we can escape the restricted shell with cowsay: Redirection is not allowed: However vim i

```bash
/bin/sudo /bin/cat /flag.txt
bash: /bin/sudo: restricted: cannot specify `/' in command names
```

**Expected:** we seem to be in a restricted shell: Normal commands don't seem to work, except for ls: We are not allowed a lot.

### analysis: Write Up (command 3)

We are welcomed by this nice cow: However, we seem to be in a restricted shell: Normal commands don't seem to work, except for ls: We are not allowed a lot. Vim seems to be a good way to escape, but after some testing you can notice that it's pretty restricted too. The challenge name and the the welcome banner are hints toward the use of cowsay. Also, it's one of the few programs allowed. GTFOBins says that we can escape the restricted shell with cowsay: Redirection is not allowed: However vim i

Documented artifact:
user@moo:~$ echo $PATH
/usr/local/rbin
user@moo:~$ ls /usr/local/rbin
cowsay  dircolors  ls  rbash  vim

**Expected:** we seem to be in a restricted shell: Normal commands don't seem to work, except for ls: We are not allowed a lot.

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Misc/Moo/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Misc/Moo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
