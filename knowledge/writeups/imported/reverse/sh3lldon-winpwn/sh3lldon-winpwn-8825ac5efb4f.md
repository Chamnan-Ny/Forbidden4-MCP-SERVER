# Reaper (Insane, Windows x64 User Mode)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7CFA1B38392F64C9`
> Repository: Sh3lldon/WinPWN
> Original path: Reaper/Reaper (Insane, Windows x64 User Mode).pdf
> Source: https://github.com/Sh3lldon/WinPWN/blob/574340936bdfe0bea7fc90c67ba79623bbc6cdd2/Reaper/Reaper%20(Insane,%20Windows%20x64%20User%20Mode).pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

First thing I always do is checking the binary. I mean the functionality of the binary without reversing. The first thing I found after running the binary is it runs on 4141 port. So we have a port, now let's connect and check. Seems this binary will check user keys and activate them. let's try to find keys. also from ftp server I downloaded the dev_keys.txt file. As you can see in this file exist some keys. Let's use some of them. (BTW if you look after the numbers, you can see that the another part looks like base64 encode. Keep in mind). Yes, the binary successfully get the key and tried to activate it. Let's search vulnerabilities.

## Concept

First thing I always do is checking the binary. I mean the functionality of the binary without reversing. The first thing I found after running the binary is it runs on 4141 port. So we have a port, now let's connect and check. Seems this binary will check user keys and activate them. let's try to find keys. also from ftp server I downloaded the dev_keys.txt file. As you can see in this file exist some keys. Let's use some of them. (BTW if you look after the numbers, you can see that the another part looks like base64 encode. Keep in mind). Yes, the binary successfully get the key and tried to activate it. Let's search vulnerabilities.

## Objective

Reproduce the documented solution for Reaper (Insane, Windows x64 User Mode) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

file

## Phases

### exploitation: Exploitation

In the exploitation part we need to create a custom rop chain and create a shellcode to get a reverse shell and read a flag. But, first of all let's create a function that parse a leaked address and convert it to base address of the binary. . [ ] host sys a rgv = 1 port = 4141 size = 2000 offset = 88 ( , ) io remote host port = . () io recv . ( ' ' ) io sendline b 1 io . recv () io . sendline ( b ' - FE A - - A - - U R hbmRhcmQgTGljZW zZQ ' ) 100 9 1 500 270 0102 3 5 . ( ) time sleep 1 . () io r

**Expected:** return a ddress This function uses to parse an address from the received message and return the address.

## Source

- Repository: `Sh3lldon/WinPWN`
- Path: `Reaper/Reaper (Insane, Windows x64 User Mode).pdf`
- Commit: `574340936bdfe0bea7fc90c67ba79623bbc6cdd2`
- URL: https://github.com/Sh3lldon/WinPWN/blob/574340936bdfe0bea7fc90c67ba79623bbc6cdd2/Reaper/Reaper%20(Insane,%20Windows%20x64%20User%20Mode).pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
