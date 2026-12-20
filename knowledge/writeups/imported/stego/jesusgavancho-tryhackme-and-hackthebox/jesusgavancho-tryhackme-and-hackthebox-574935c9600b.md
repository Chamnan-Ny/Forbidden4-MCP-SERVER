# One Piece

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67B9B002526E13BC`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: One Piece.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/One%20Piece.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

A CTF room based on the wonderful manga One Piece. Can you become the Pirate King?

## Concept

A CTF room based on the wonderful manga One Piece. Can you become the Pirate King?

## Objective

Reproduce the documented solution for One Piece and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 2 Road Poneglyphs
- Task 3 Laugh Tale

## Tools

nmap, gobuster, netcat, python, strings, file, exiftool, steghide, tcpdump, hydra, cyberchef, dcode

## Phases

### analysis: Task 2  Road Poneglyphs

In order to reach Laugh Tale, the island where the One Piece is located, you must collect the 4 Road Poneglyphs. Answer the questions below What is the name of the tree that contains the 1st Road Poneglyph? the whale* What is the name of the 1st pirate you meet navigating the Apache Sea? Only Sea, It's Not Terrible Donquixote Doflamingo* What is the name of the 2nd island you reach navigating the Apache Sea? Whole Cake* What is the name of the friend you meet navigating the Apache Sea? Buggy the

**Expected:** ┌──(witty㉿kali)-[~/Downloads/mnemonic/backups/Mnemonic]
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
😵 https://admin.tryhackme.com

[~] The config file is expected to be at "/home/witty/.rustscan.toml"
[~] Automatically increasing ulimit value to 5500.
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
Open {target_ip}:21
Open {target_ip}:22
Open {target_ip}:80
[~] Starting Script(s)
[>] Script to be run Some("nmap -vvv -p {{port}} {{ip}}")

Host discovery disabled (-Pn). All addresses

### analysis: Task 3  Laugh Tale

You are now able to reach Laugh Tale. Can you find the One Piece? Answer the questions below Who is on Laugh Tale at the same time as Luffy? Marshall D Teach* What allowed Luffy to win the fight? willpower* What is the One Piece? S3cr3ts_0f_tH3_W0rlD_&_0f_Th3_P@st$* [[Mnemonic]]

**Expected:** ┌──(witty㉿kali)-[~]
└─$ ssh M0nk3y_D_7uffy@{target_ip}                    
The authenticity of host '{target_ip} ({target_ip})' can't be established.
ED25519 key fingerprint is SHA256:nL2dVf0XNxY1c00+jMSTep+9eHaHoDI9XIfe/nIVlRA.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '{target_ip}' (ED25519) to the list of known hosts.
M0nk3y_D_7uffy@{target_ip}'s password: 
<REDACTED_SECRET> to Ubuntu 18.04.4 LTS (GNU/Linux 4.15.0-041500-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

18 packages can be updated.
13 updates are security updates.

Last login: Fri Aug 14 15:23:58 2020 from {target_ip}
M0nk3y_D_7uffy@Laugh-Tale:~$ id
uid=1001(M0nk3y_D_7uffy) gid=1001(luffy) groups=1001(luffy)
M0nk3y_D_7uffy@Laugh-Tale:~$ ls -lah
total 56K
drwxr-xr-x  8 M0nk3y_D_7uffy luffy 4.0K Jul 29  2020 .
d

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `One Piece.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/One%20Piece.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
