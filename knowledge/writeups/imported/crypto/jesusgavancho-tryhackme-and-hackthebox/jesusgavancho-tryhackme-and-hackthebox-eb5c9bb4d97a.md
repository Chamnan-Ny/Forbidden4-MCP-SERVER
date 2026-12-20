# Hit me!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B27147CE09F1FB99`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Mnemonic.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Mnemonic.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

How many open ports? 3* what is the ssh port number? 1337* what is the name of the secret file? backups.zip*

## Concept

How many open ports? 3* what is the ssh port number? 1337* what is the name of the secret file? backups.zip*

## Objective

Reproduce the documented solution for Hit me! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 2 Enumerate
- Task 3 Credentials
- Task 4 Hack the machine

## Tools

nmap, gobuster, dirb, wget, python, file, exiftool, john, hydra, git

## Phases

### enumeration: Task 2  Enumerate

How many open ports? 3* what is the ssh port number? 1337* what is the name of the secret file? backups.zip*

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
🌍HACK THE PLANET🌍

[~] The config file is expected to be at "/home/witty/.rustscan.toml"
[~] Automatically increasing ulimit value to 5500.
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
Open {target_ip}:21
Open {target_ip}:80
Open {target_ip}:1337
[~] Starting Script(s)
[>] Script to be run Some("nmap -vvv -p {{port}} {{ip}}")

Host discovery disabled (-Pn). All addresses will be marked 'up' and scan times may b

### analysis: Task 3  Credentials

ftp user name? ftpuser* ftp password? love4ever* What is the ssh username? james* What is the ssh password? bluelove* What is the condor password? mnemonic encryption "image based" pasificbell1981*

**Expected:** ┌──(witty㉿kali)-[~/Downloads/mnemonic]
└─$ zip2john backups.zip > backups_hash
ver 1.0 backups.zip/backups/ is not encrypted, or stored with non-handled compression type
ver 2.0 efh 5455 efh 7875 backups.zip/backups/note.txt PKZIP Encr: TS_chk, cmplen=67, decmplen=60, crc=AEE718A8 ts=24E2 cs=24e2 type=8
                                                                                  
┌──(witty㉿kali)-[~/Downloads/mnemonic]
└─$ john --wordlist=/usr/share/wordlists/rockyou.txt backups_hash 
Using default input encoding: UTF-8
Loaded 1 password hash (PKZIP [32/64])
Will run 4 OpenMP threads
Press 'q' or Ctrl-C to abort, almost any other key for status
00385007         (backups.zip/backups/note.txt)     
1g 0:00:00:05 DONE (2023-07-07 15:45) 0.1841g/s 2628Kp/s 2628Kc/s 2628KC/s 0066365..001905apekto
Use the "--show" option to display all of the cracked passwords reliably
Session completed. 

┌──(witty㉿kali)-[~/Downloads/mnemonic]
└─$ cat backups/note.txt 
@vill

James new ftp username: ftp

### analysis: Task 4  Hack the machine

Answer the questions below user.txt <REDACTED_FLAG>* root.txt <REDACTED_FLAG>* [[Super-Spam]]

**Expected:** ┌──(witty㉿kali)-[~/Downloads/mnemonic/backups/Mnemonic]
└─$ ssh condor@{target_ip} -p1337
condor@{target_ip}'s password: 
<REDACTED_SECRET> to Ubuntu 18.04.4 LTS (GNU/Linux 4.15.0-111-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Fri Jul  7 20:39:18 UTC 2023

  System load:  0.0                Processes:           93
  Usage of /:   34.3% of 12.01GB   Users logged in:     0
  Memory usage: 34%                IP address for eth0: {target_ip}
  Swap usage:   0%

  => There is 1 zombie process.

51 packages can be updated.
0 updates are security updates.

Failed to connect to https://changelogs.ubuntu.com/meta-release-lts. Check your Internet connection or proxy settings

Last login: Tue Jul 14 17:58:10 2020 from {target_ip}
condor@mnemonic:~$ id
uid=1002(condor) gid=1002(condor) groups=1002(condor)
condor@mnemonic:~$ ls
'aHR0cHM6Ly9pLnl0aW1nLmNvbS92aS9LL

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Mnemonic.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Mnemonic.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
