# Trivial Flag Transfer Protocol

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82605D962F81C318`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Forensics/Trivial Flag Transfer Protocol/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Forensics/Trivial%20Flag%20Transfer%20Protocol/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

When looking at the packet capture using Wireshark, I noticed there were a lot of files. ~~For some reason I thought TFTP wasn't a legit protocol and was instead, something Pico made up but uhhhh I looked into it after solving this question lol.~~ To extract the files ~~watch this video~~, on Wireshark: File > Export Objects > TFTP which shows all the files recorded in the packet capture Click "Save All" to save them. The files included instructions.txt, plan, program.deb, picture1.bmp, picture2.bmp, and picture3.bmp. Let's analyze each of them individually.

## Concept

When looking at the packet capture using Wireshark, I noticed there were a lot of files. ~~For some reason I thought TFTP wasn't a legit protocol and was instead, something Pico made up but uhhhh I looked into it after solving this question lol.~~ To extract the files ~~watch this video~~, on Wireshark: File > Export Objects > TFTP which shows all the files recorded in the packet capture Click "Save All" to save them. The files included instructions.txt, plan, program.deb, picture1.bmp, picture2.bmp, and picture3.bmp. Let's analyze each of them individually.

## Objective

Reproduce the documented solution for Trivial Flag Transfer Protocol and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- instructions.txt
- plan
- steghide and finally solving

## Tools

file, steghide, wireshark

## Phases

### analysis: instructions.txt

Here are the contents of instructions.txt: Wow! Encrypted data! My first thought was a substitution of some sort. It turned out to be ROT13 I actually thought this was nonsense at first so I'll add in the spaces for you XD TFTP DOESNT ENCRYPT OUR TRAFFIC SO WE MUST DISGUISE OUR FLAG TRANSFER. FIGURE OUT A WAY TO HIDE THE FLAG AND I WILL CHECK BACK FOR THE PLAN Check back for the plan? Ok onto the the plan!

**Expected:** GSGCQBRFAGRAPELCGBHEGENSSVPFBJRZHFGQVFTHVFRBHESYNTGENAFSRE.SVTHERBHGNJNLGBUVQRGURSYNTNAQVJVYYPURPXONPXSBEGURCYNA
...
TFTPDOESNTENCRYPTOURTRAFFICSOWEMUSTDISGUISEOURFLAGTRANSFER.FIGUREOUTAWAYTOHIDETHEFLAGANDIWILLCHECKBACKFORTHEPLAN

### analysis: plan

Here are the raw contents of plan: Once again, it is encrypted using ROT13. Here's the decrypted message Here's some spaces: I USED THE PROGRAM AND HID IT WITH-DUE DILIGENCE. CHECK OUT THE PHOTOS Hmmm "used the program"

**Expected:** VHFRQGURCEBTENZNAQUVQVGJVGU-QHRQVYVTRAPR.PURPXBHGGURCUBGBF
...
IUSEDTHEPROGRAMANDHIDITWITH-DUEDILIGENCE.CHECKOUTTHEPHOTOS

### analysis: steghide and finally solving

There's a part on steghide's README titled "Quick-Start" that explains how to use it. I used the command steghide info picture3.bmp (no particular reason to start with 3, in this case it's just that picture3 is the one that had all the juicy info like the flag) and it prompted me for a passcode. ~~I was going to bruteforce the passcode~~ I remembered the contents of plan: ANDHIDITWITH-DUEDILIGENCE What if "DUEDILIGENCE" was the password the flag is hidden with? With "DUEDILIGENCE" as the passwor

**Expected:** IUSEDTHEPROGRAMANDHIDITWITH-DUEDILIGENCE.CHECKOUTTHEPHOTOS

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Forensics/Trivial Flag Transfer Protocol/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Forensics/Trivial%20Flag%20Transfer%20Protocol/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
