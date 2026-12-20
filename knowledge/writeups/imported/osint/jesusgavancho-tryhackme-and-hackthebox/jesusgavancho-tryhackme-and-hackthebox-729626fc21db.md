# Different CTF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-00A8E53E60B24711`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Different CTF.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Different%20CTF.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** Different CTF.md
**Difficulty:** 

## Description

Start Machine MACHINE_IP ﻿Hello there We will tend to think differently in this room. In fact, we will understand that what we see is not what we think, and if you go beyond the purpose, you will disappear in the room, fall into a rabbit hole.﻿ Answer the questions below How many ports are open ? 2* What is the name of the secret directory ? /announcements*

## Concept

Start Machine MACHINE_IP ﻿Hello there We will tend to think differently in this room. In fact, we will understand that what we see is not what we think, and if you go beyond the purpose, you will disappear in the room, fall into a rabbit hole.﻿ Answer the questions below How many ports are open ? 2* What is the name of the secret directory ? /announcements*

## Objective

Reproduce the documented solution for Different CTF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1 Basic scan
- Task 2 Localhost

## Tools

nmap, dirb, wget, netcat, python, file, cyberchef, ltrace

## Phases

### recon: Task 1  Basic scan

Start Machine MACHINE_IP ﻿Hello there We will tend to think differently in this room. In fact, we will understand that what we see is not what we think, and if you go beyond the purpose, you will disappear in the room, fall into a rabbit hole.﻿ Answer the questions below How many ports are open ? 2* What is the name of the secret directory ? /announcements*

**Expected:** ┌──(witty㉿kali)-[~/Downloads]
└─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A -Pn
.----. .-. .-. .----..---.  .----. .---.   .--.  .-. .-.
| {}  }| { } |{ {__ {_   _}{ {__  /  ___} / {} \ |  `| |
| .-. \| {_} |.-._} } | |  .-._} }\     }/  /\  \| |\  |
`-' `-'`-----'`----'  `-'  `----'  `---' `-'  `-'`-' `-'
The Modern Day Port Scanner.
________________________________________
: https://discord.gg/GFrQsGy           :
: https://github.com/RustScan/RustScan :
 --------------------------------------
Nmap? More like slowmap.🐢

[~] The config file is expected to be at "/home/witty/.rustscan.toml"
[~] Automatically increasing ulimit value to 5500.
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
Open {target_ip}:21
Open {target_ip}:80
[~] Starting Script(s)
[>] Script to be run Some("nmap -vvv -p {{port}} {{ip}}")

Host discovery disabled (-Pn). All addresses will be marked 'up' and scan times may be slower.
[~] Star

### analysis: Task 2  Localhost

This place will be solved from inside after receiving a shell Answer the questions below Web flag ? <REDACTED_FLAG>* User flag ? <REDACTED_FLAG>* Root flag ? From HEX, To Base85 <REDACTED_FLAG>* [[Uranium CTF]]

**Expected:** download the 2 files
┌──(witty㉿kali)-[~]
└─$ stegseek austrailian-bulldog-ant.jpg /home/witty/Downloads/wordlist.txt 
StegSeek 0.6 - https://github.com/RickdeJager/StegSeek

[i] Found passphrase: "123adanaantinwar"
[i] Original filename: "user-pass-ftp.txt".
[i] Extracting to "austrailian-bulldog-ant.jpg.out".

┌──(witty㉿kali)-[~]
└─$ cat austrailian-bulldog-ant.jpg.out 
RlRQLUxPR0lOClVTRVI6IGhha2FuZnRwClBBU1M6IDEyM2FkYW5hY3JhY2s=
                                                                                    
┌──(witty㉿kali)-[~]
└─$ echo "RlRQLUxPR0lOClVTRVI6IGhha2FuZnRwClBBU1M6IDEyM2FkYW5hY3JhY2s=" | base64 -d
FTP-LOGIN
USER: hakanftp
PASS: 123adanacrack 

┌──(witty㉿kali)-[~]
└─$ ftp {target_ip}  
Connected to {target_ip}.
220 (vsFTPd 3.0.3)
Name ({target_ip}:witty): hakanftp
331 Please specify the password.
Password: 
230 Login successful.
Remote system type is UNIX.
Using binary mode to transfer files.
ftp> ls -lah
229 Entering Extended Passive Mode (|||45100|)
150 Here comes t

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Different CTF.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Different%20CTF.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
