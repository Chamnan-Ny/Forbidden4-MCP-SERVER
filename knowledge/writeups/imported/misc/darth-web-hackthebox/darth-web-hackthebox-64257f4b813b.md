# Networked - Linux (Easy)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF8CE9E7B463609F`
> Repository: darth-web/HackTheBox
> Original path: Mirai/Readme.md
> Source: https://github.com/darth-web/HackTheBox/blob/6b3727180d967815cad4c88509526ae037cb87e2/Mirai/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

Mirai was quite a fun box. It involved a RaspberryPi device with PiHole with the default username and password. While I was able to easily escalate privileges to become root, I needed to use lsblk to retrieve the deleted flag.

## Concept

Mirai was quite a fun box. It involved a RaspberryPi device with PiHole with the default username and password. While I was able to easily escalate privileges to become root, I needed to use lsblk to retrieve the deleted flag.

## Objective

Reproduce the documented solution for Networked - Linux (Easy) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- SSH > Raspberry Pi

## Tools

gobuster, strings, file, docker

## Phases

### enumeration: Enumeration

I started Enumeration by running Rustscan on the the target.

**Expected:** rustscan -a $machine_IP -- -A -sV -sC -T4 -vv

-sC - Script Scan
-sV - Version Scan
-T4 - Timing Template
-A  - Aggresive Scan Options
-vv - Verbosity level

rustscan -a $machine_IP -- -A -sV -sC -T4 -v
.----. .-. .-. .----..---.  .----. .---.   .--.  .-. .-.
| {}  }| { } |{ {__ {_   _}{ {__  /  ___} / {} \ |  `| |
| .-. \| {_} |.-._} } | |  .-._} }\     }/  /\  \| |\  |
`-' `-'`-----'`----'  `-'  `----'  `---' `-'  `-'`-' `-'
The Modern Day Port Scanner.
________________________________________
: https://discord.gg/GFrQsGy           :
: https://github.com/RustScan/RustScan :
 --------------------------------------
Please contribute more quotes to our GitHub https://github.com/rustscan/rustscan

[~] The config file is expected to be at "/root/.rustscan.toml"
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
[!] Your file limit is very small, which negatively impacts RustScan's speed. Use the Docker image, or up the Ulimi

### analysis: SSH > Raspberry Pi

I was able to use the default Raspberry Pi credentials of pi:raspberry to SSH into the box. Once I was in I found that the user could run anything as root. While I was able to read the user.txt file, I wasn't able to get a clear root.txt file. I then ran lsblk to view mounted folders. I can use the strings command to view the hidden content in this mount and subsequently read the root.txt file.

**Expected:** root@raspberrypi:~# cat root.txt 
I lost my original root.txt! I think I may have a backup on my USB stick...

## Source

- Repository: `darth-web/HackTheBox`
- Path: `Mirai/Readme.md`
- Commit: `6b3727180d967815cad4c88509526ae037cb87e2`
- URL: https://github.com/darth-web/HackTheBox/blob/6b3727180d967815cad4c88509526ae037cb87e2/Mirai/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
