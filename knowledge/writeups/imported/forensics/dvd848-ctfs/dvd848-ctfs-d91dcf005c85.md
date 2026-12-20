# Trivial Flag Transfer Protocol

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35612B7B7CAE0557`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Trivial_Flag_Transfer_Protocol.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Trivial_Flag_Transfer_Protocol.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

Figure out how they moved the flag. A network capture was attached.

## Concept

Figure out how they moved the flag. A network capture was attached.

## Objective

Reproduce the documented solution for Trivial Flag Transfer Protocol and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file, steghide, tshark

## Phases

### exploitation: Solution

Let's check the protocol statistics of the capture: Looks like most of the traffic is TFTP (Trivial File Transfer Protocol). Let's extract any files sent in the session: We got two text files, three images, and a program. The text files contain the following contents: This looks like a code, hopefully a simple substitution cipher. Using this online service we can crack it: Let's check the program: This is steghide, a stenography program used to hide files within other files. We can use it to ext

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Trivial_Flag_Transfer_Protocol]
└─$ tshark -qz io,phs -r tftp.pcapng

===================================================================
Protocol Hierarchy Statistics
Filter:

eth                                      frames:152413 bytes:47086514
  ip                                     frames:152399 bytes:47085800
    udp                                  frames:152399 bytes:47085800
      tftp                               frames:152395 bytes:47084936
        data                             frames:76192 bytes:42512764
      ssdp                               frames:4 bytes:864
  arp                                    frames:14 bytes:714
===================================================================
```

**Expected:** tftp doesnt encrypt our traffic so we must disguise our flag transfer figure out a way to hide the flag and i will check back for the plan

i used the program and hid it with due diligence check out the photos
...
i used the program and hid it with due diligence check out the photos

### exploitation: Solution (command 2)

Let's check the protocol statistics of the capture: Looks like most of the traffic is TFTP (Trivial File Transfer Protocol). Let's extract any files sent in the session: We got two text files, three images, and a program. The text files contain the following contents: This looks like a code, hopefully a simple substitution cipher. Using this online service we can crack it: Let's check the program: This is steghide, a stenography program used to hide files within other files. We can use it to ext

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Trivial_Flag_Transfer_Protocol]
└─$ tshark -r tftp.pcapng --export-objects "tftp,exported_objects" -2 > /dev/null

┌──(user@kali)-[/media/sf_CTFs/pico/Trivial_Flag_Transfer_Protocol]
└─$ file exported_objects/*
exported_objects/instructions.txt: ASCII text
exported_objects/picture1.bmp:     PC bitmap, Windows 3.x format, 605 x 454 x 24, image size 824464, resolution 5669 x 5669 px/m, cbSize 824518, bits offset 54
exported_objects/picture2.bmp:     data
exported_objects/picture3.bmp:     data
exported_objects/plan:             ASCII text
exported_objects/program.deb:      Debian binary package (format 2.0), with control.tar.gz, data compression xz
```

**Expected:** tftp doesnt encrypt our traffic so we must disguise our flag transfer figure out a way to hide the flag and i will check back for the plan

i used the program and hid it with due diligence check out the photos
...
i used the program and hid it with due diligence check out the photos

### exploitation: Solution (command 3)

Let's check the protocol statistics of the capture: Looks like most of the traffic is TFTP (Trivial File Transfer Protocol). Let's extract any files sent in the session: We got two text files, three images, and a program. The text files contain the following contents: This looks like a code, hopefully a simple substitution cipher. Using this online service we can crack it: Let's check the program: This is steghide, a stenography program used to hide files within other files. We can use it to ext

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Trivial_Flag_Transfer_Protocol]
└─$ cat exported_objects/instructions.txt
GSGCQBRFAGRAPELCGBHEGENSSVPFBJRZHFGQVFTHVFRBHESYNTGENAFSRE.SVTHERBHGNJNLGBUVQRGURSYNTNAQVJVYYPURPXONPXSBEGURCYNA
┌──(user@kali)-[/media/sf_CTFs/pico/Trivial_Flag_Transfer_Protocol]
└─$ cat exported_objects/plan
VHFRQGURCEBTENZNAQUVQVGJVGU-QHRQVYVTRAPR.PURPXBHGGURCUBGBF
```

**Expected:** tftp doesnt encrypt our traffic so we must disguise our flag transfer figure out a way to hide the flag and i will check back for the plan

i used the program and hid it with due diligence check out the photos
...
i used the program and hid it with due diligence check out the photos

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Trivial_Flag_Transfer_Protocol.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Trivial_Flag_Transfer_Protocol.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
