# Trivial Flag Transfer Protocol

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CBB1363B5D947409`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/103

## Concept

Challenge link: https://learn.cylabacademy.org/library/103

## Objective

Reproduce the documented solution for Trivial Flag Transfer Protocol and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Analyse the transfered files
- Analyse the transfered files (command 2)

## Tools

file, steghide, wireshark, tshark

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/103

**Expected:** Level: Medium
Points: 90
Tags: picoCTF 2021, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DANNY

Description:
Figure out how they moved the flag.

Hints:
1. What are some other ways to hide data?

### exploitation: Solution

The challenge name suggests that we should focus on the Trivial File Transfer Protocol (TFTP). Open up the PCAP-file in Wireshark. Wireshark can extract any files transfered with TFTP for us. In the File-menu, select Export Objects -> TFTP. Then click Save All. [!WARNING] It seems later versions of Wireshark doesn't extract the instructions.txt file correctly. You might need manually extract its contents from packet #3 with tshark and xxd.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ tshark -r tftp.pcapng -Y "frame.number == 3" -T fields -e data.data | xxd -r -p
GSGCQBRFAGRAPELCGBHEGENSSVPFBJRZHFGQVFTHVFRBHESYNTGENAFSRE.SVTHERBHGNJNLGBUVQRGURSYNTNAQVJVYYPURPXONPXSBEGURCYNA

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ tshark -r tftp.pcapng -Y "frame.number == 3" -T fields -e data.data | xxd -r -p > instructions.txt
```

### analysis: Analyse the transfered files

We now have six files Let's start with the text files Hhm, this looks like ROT13.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ file *
instructions.txt: ASCII text
picture1.bmp:     PC bitmap, Windows 3.x format, 605 x 454 x 24, image size 824464, resolution 5669 x 5669 px/m, cbSize 824518, bits offset 54
picture2.bmp:     PC bitmap, Windows 3.x format, 4032 x 3024 x 24, image size 36578304, resolution 5669 x 5669 px/m, cbSize 36578358, bits offset 54
picture3.bmp:     PC bitmap, Windows 3.x format, 807 x 605 x 24, image size 1466520, resolution 5669 x 5669 px/m, cbSize 1466574, bits offset 54
plan:             ASCII text
program.deb:      Debian binary package (format 2.0), with control.tar.gz, data compression xz
```

### analysis: Analyse the transfered files (command 2)

We now have six files Let's start with the text files Hhm, this looks like ROT13.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ cat instructions.txt
GSGCQBRFAGRAPELCGBHEGENSSVPFBJRZHFGQVFTHVFRBHESYNTGENAFSRE.SVTHERBHGNJNLGBUVQRGURSYNTNAQVJVYYPURPXONPXSBEGURCYNA

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ cat plan
VHFRQGURCEBTENZNAQUVQVGJVGU-QHRQVYVTRAPR.PURPXBHGGURCUBGBF
```

### exploitation: Decode the text files

We can decode them with a prepackaged rot13 tool from either hxtools or bsdgames. It's a bit hard to read without spaces but the files contain:

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ rot13 plan
IUSEDTHEPROGRAMANDHIDITWITH-DUEDILIGENCE.CHECKOUTTHEPHOTOS

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ rot13 instructions.txt
TFTPDOESNTENCRYPTOURTRAFFICSOWEMUSTDISGUISEOURFLAGTRANSFER.FIGUREOUTAWAYTOHIDETHEFLAGANDIWILLCHECKBACKFORTHEPLAN
```

**Expected:** plan: I USED THE PROGRAM AND HID IT WITH - DUE DILIGENCE. CHECK OUT THE PHOTOS

instructions.txt: TFTP DOESNT ENCRYPT OUR TRAFFIC SO WE MUST DISGUISE OUR FLAG TRANSFER.
   FIGURE OUT AWAY TO HIDE THE FLAG AND I WILL CHECK BACK FOR THE PLAN

### analysis: Unpack the program.deb file

Analysing the program.deb file I saw that it contains a control.tar.gz file We can unpack it with ar and then gunzip and untar it Check out the md5sums file And the control file Ok, so steghide have been used to hide the flag in one of the pictures.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ head -n 4 program.deb
!
debian-binary   1413331375  0     0     100644  4         `
2.0
control.tar.gz  1413331375  0     0     100644  1250      `
```

### analysis: Unpack the program.deb file (command 2)

Analysing the program.deb file I saw that it contains a control.tar.gz file We can unpack it with ar and then gunzip and untar it Check out the md5sums file And the control file Ok, so steghide have been used to hide the flag in one of the pictures.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ ar x program.deb

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ gunzip control.tar.gz
gzip: control.tar: Value too large for defined data type

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ tar xvf control.tar
./
./md5sums
./control
```

### analysis: Unpack the program.deb file (command 3)

Analysing the program.deb file I saw that it contains a control.tar.gz file We can unpack it with ar and then gunzip and untar it Check out the md5sums file And the control file Ok, so steghide have been used to hide the flag in one of the pictures.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ cat md5sums
71bdab1263ab4b8d28f34afa5f0ab121  usr/bin/steghide
11db80c2a5dbb9c6107853b08aeacc49  usr/share/doc/steghide/ABOUT-NLS.gz
57deb17212483b49f89587180d4d67d4  usr/share/doc/steghide/BUGS
72c7831222483f5c6d96ac2a8ca7ad48  usr/share/doc/steghide/CREDITS
adbb29f44a5e5eefda3c3d756cc15ab1  usr/share/doc/steghide/HISTORY
fe7cac39a1a1ef0975d24dfcf02f09b7  usr/share/doc/steghide/LEAME.gz
85587b9213ca2301eb450aad574d5f87  usr/share/doc/steghide/README.gz
a9e03fa8166b8fa918c81db1855b68d1  usr/share/doc/steghide/TODO
09d7710e276a06c4a3f3bc81b3b86a41  usr/share/doc/steghide/changelog.Debian.amd64.gz
e454b20fdc2208f8170e28b90b6d43f7  usr/share/doc/steghide/changelog.Debian.gz
1a2e10366a3a55d7a4cb5fc3c87a6bf7  usr/share/doc/steghide/changelog.gz
df8c0ea893b3f6f64a917824c6c9d224  usr/share/doc/steghide/copyright
fc53645374c583f11f628331be710d9a  usr/share/locale/de/LC_MESSAGES/steghide.mo
b8ceabc96f9bffd9157103e1a86be33f  usr/share/locale/es/LC_MESSAGES/steghide.mo
87ee9a19bb49b217dad67b5a889bb1d1  usr/share/locale/fr/LC_MESSAGES/steghide.mo
dbc3a8e974ccf7e91da81aca4a5c1605  usr/share/locale/ro/LC_MESSAGES/steghide.mo
921a5afd279097e4ed359ce3767068f5  usr/share/man/man1/steghide.1.gz
```

### flag_recovery: Get the flag

First I tried to extract without a password (that is an empty password) But that didn't work. So I went back to the text files looking for clues about the password. From the plan file So I tried the password DUEDILIGENCE and that worked For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ steghide extract -sf picture1.bmp
Enter passphrase:
steghide: could not extract any data with that passphrase!

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ steghide extract -sf picture2.bmp
Enter passphrase:
steghide: could not extract any data with that passphrase!

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ steghide extract -sf picture3.bmp
Enter passphrase:
steghide: could not extract any data with that passphrase!
```

**Expected:** IUSEDTHEPROGRAMANDHIDITWITH-DUEDILIGENCE.CHECKOUTTHEPHOTOS

### flag_recovery: Get the flag (command 2)

First I tried to extract without a password (that is an empty password) But that didn't work. So I went back to the text files looking for clues about the password. From the plan file So I tried the password DUEDILIGENCE and that worked For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ steghide extract -sf picture1.bmp
Enter passphrase:
steghide: could not extract any data with that passphrase!

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ steghide extract -sf picture2.bmp
Enter passphrase:
steghide: could not extract any data with that passphrase!

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ steghide extract -sf picture3.bmp
Enter passphrase:
wrote extracted data to "flag.txt".

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol]
└─$ cat flag.txt
<REDACTED_FLAG>
```

**Expected:** IUSEDTHEPROGRAMANDHIDITWITH-DUEDILIGENCE.CHECKOUTTHEPHOTOS

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Forensics/Trivial_Flag_Transfer_Protocol.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
