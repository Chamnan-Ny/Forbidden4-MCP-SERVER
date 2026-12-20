# CCT2019

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1FB8F21208050E09`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: CCT2019.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/CCT2019.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** CCT 2019.md
**Difficulty:** 

## Description

Legacy challenges from the US Navy Cyber Competition Team 2019 Assessment sponsored by US TENTH Fleet

## Concept

Legacy challenges from the US Navy Cyber Competition Team 2019 Assessment sponsored by US TENTH Fleet

## Objective

Reproduce the documented solution for CCT2019 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CCT2019 - pcap1
- CCT2019 - re3
- CCT2019 - for1
- CCT2019 - crypto1

## Tools

netcat, python, checksec, strings, file, exiftool, steghide, foremost, wireshark, tshark, dcode, ghidra, strace, pycryptodome

## Phases

### analysis: CCT2019 - pcap1

This is a pcap-focused challenge originally created for the U.S. Navy Cyber Competition Team 2019 Assessment. Although the assessment is over, the created challenges are provided for community consumption here. If you find the right clues, they will guide you to the next step. I did include some red herrings in this challenge, but you can stay on track by focusing on pcap-related skills. HINT1: It's a pcap challenge. If you're doing stego or re, you're either down a rabbit hole or there's an eas

**Expected:** Not yet (insane) After lot of practicing, passing Osiris 3 times and more :)

┌──(witty㉿kali)-[~/Downloads]
└─$ mv pcap2.pcapng CCT2019 
                                                                                                             
┌──(witty㉿kali)-[~/Downloads]
└─$ cd CCT2019 
                                                                                                             
┌──(witty㉿kali)-[~/Downloads/CCT2019]
└─$ file pcap2.pcapng                          
pcap2.pcapng: pcapng capture file - version 1.0

┌──(witty㉿kali)-[~/Downloads/CCT2019]
└─$ wireshark pcap2.pcapng

uploading to virus total

 File encapsulation USB packets with USBPcap header
Number of packets 20
Data size 2308 kB
Start time 2019-07-21 02:39:27
File type pcap
End time 2019-07-21 02:39:27
Capture duration 0.114676 seconds 

usb.device_address==7 && usb.capdata

More precisely, the interesting data is stored in the field 'Leftover Capture Data', so we righ-click on it and select 'Apply as C

### analysis: CCT2019 - re3

Download Task Files There's some kind of a high security lock blocking the way. Defeat the GUI to claim your key! NOTE: The key is a 32-character hex blob and doesn't follow the CCT{.*} format. It'll be apparent when you've found it. If you need a Windows machine to help reverse engineering this, please use the Windows base room. Answer the questions below What is the key to re3? (Hey, that rhymes) 31C02DCFDE2FCF727016E2A7054B6DA5*

**Expected:** last flag

┌──(witty㉿kali)-[~/Downloads/CCT2019]
└─$ mv ../re3.exe re3.exe                                         
                                                                                  
┌──(witty㉿kali)-[~/Downloads/CCT2019]
└─$ ls
crypt1c.py
crypto1a_flag.txt
crypto1a.txt
crypto1a.zip
crypto1b_flag.txt
crypto1b.txt
crypto1b.zip
crypto1c.txt
crypto1.zip
encoder.py
for18f90d68390b565c308871a52c6572de8.for1_8f90d68390b565c308871a52c6572de8
output2.bin
pcap2.pcapng
rail_decoder.py
raw
re3.exe
results

└─$ file re3.exe       
re3.exe: PE32 executable (GUI) Intel 80386 Mono/.Net assembly, for MS Windows, 3 sections

──(witty㉿kali)-[~/Downloads/CCT2019]
└─$ strings re3.exe 
!This program cannot be run in DOS mode.
.text
`.rsrc
@.reloc
cdacb
}\]V
@[R__
CR@@
rTRZ]
tZEV
@As7
lSystem.Resources.ResourceReader, mscorlib, Version={target_ip}, Culture=neutral, PublicKeyToken=b77a5c561934e089#System.Resources.RuntimeResourceSet
PADPADP
lSystem.Resources.ResourceReader, mscorlib, Version=4.0.0

### analysis: CCT2019 - for1

Download Task Files UPDATE: There was a bug found in cryptii that has now been fixed, but will cause issues on the final step of the challenge. For now, when you find the the cipher text FSXL PXTH EKYT DJXS PYMO JLAY VPRP VO, replace it with this cipher text instead: JHSL PGLW YSQO DQVL PFAO TPCY KPUD TF. Everything else at that step, e.g., the configuration file can remain as-is. I intend to update the challenge file to correct this issue, but this will serve as a temporary fix until that time.

**Expected:** ┌──(witty㉿kali)-[~/Downloads]
└─$ mkdir CCT2019                                                
                                                                                                             
┌──(witty㉿kali)-[~/Downloads]
└─$ mv for18f90d68390b565c308871a52c6572de8.for1_8f90d68390b565c308871a52c6572de8 CCT2019
                                                                                                             
┌──(witty㉿kali)-[~/Downloads]
└─$ cd CCT2019                                                   
                                                                                                             
┌──(witty㉿kali)-[~/Downloads/CCT2019]
└─$ ls                 
for18f90d68390b565c308871a52c6572de8.for1_8f90d68390b565c308871a52c6572de8
                                                                                                             
┌──(witty㉿kali)-[~/Downloads/CCT2019]
└─$ file for18f90d68390b565c308871a52c6572de8.for1_8f90d68390b565c308871a

### analysis: CCT2019 - crypto1

Download Task Files Find ye some flags. There are three parts to this challenge, each with its own flag. Solve crypto1a obtain the crypto1a flag and to unlock crypto1b. Solve crypto1b to obtain the crypto1b flag and unlock crypto1c. Solve crypto1c and you'll have all three flags. HINT1: crypto1a and crypto1b can be solved with freely available online tools HINT2: For crypto1c, you probably have to code a solution to solve it as I'm not aware of any online tools for this variant. It's not complex

**Expected:** ┌──(witty㉿kali)-[~/Downloads]
└─$ mv crypto1.zip CCT2019 
                                                                                   
┌──(witty㉿kali)-[~/Downloads]
└─$ cd CCT2019 
                                                                                   
┌──(witty㉿kali)-[~/Downloads/CCT2019]
└─$ ls
crypto1.zip
for18f90d68390b565c308871a52c6572de8.for1_8f90d68390b565c308871a52c6572de8
results

┌──(witty㉿kali)-[~/Downloads/CCT2019]
└─$ cat crypto1a.txt 
Ab .aof y.jdbc'g. urp ornkcbi Ja.oap ogxoycygycrb jcld.po ,cnn rbnf i.y frg or uap x.jago. ru lgbjygaycrb ofmxrnov  Oycnnw cy odrgne i.y frg jnro. .brgid yr ucigp. rgy yd. p.oyv  Xgy jab frg ucigp. rgy yd. t.f ,dcjd dall.bo yr x. yd. bam. ru yd. _nafrgy_ ,dcjd jp.ay.e ydcov Ajygannfw frg dae x.yy.p .by.p cy ydpcj. hgoy yr x. oau. (ann nr,.p[jao. cu frg ln.ao.)v 

https://www.dcode.fr/keyboard-change-cipher

dvorak

qwerty

aN EASY TECHNIQUE FOR SOLVING cAESAR SUBSTITUTION CIPHERS WILL ONLY GET YOU SO FAR BECAUSE OF PUNCTU

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `CCT2019.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/CCT2019.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
