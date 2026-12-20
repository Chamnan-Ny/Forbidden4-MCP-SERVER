# Traverxec - Linux (Easy)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46B163341EAC5158`
> Repository: darth-web/HackTheBox
> Original path: Traverxec/Readme.md
> Source: https://github.com/darth-web/HackTheBox/blob/6b3727180d967815cad4c88509526ae037cb87e2/Traverxec/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Traverxec was an interesting box that involved exploiting a RCE vulnerability in a webserver called Nostromo. I was able to get SSH access eventually and escalate this to fully compromise the machine.

## Concept

Traverxec was an interesting box that involved exploiting a RCE vulnerability in a webserver called Nostromo. I was able to get SSH access eventually and escalate this to fully compromise the machine.

## Objective

Reproduce the documented solution for Traverxec - Linux (Easy) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Port 80 - HTTP
- Port 80 - HTTP (command 2)
- Port 80 - HTTP (command 3)

## Tools

nmap, gobuster, nikto, wget, python, file, hashcat, john, docker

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
Nmap? More like slowmap.🐢

[~] The config file is expected to be at "/root/.rustscan.toml"
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
[!] Your file limit is very small, which negatively impacts RustScan's speed. Use the Docker image, or up the Ulimit with '--ulimit 5000'. 
Open $machine_IP:22
Open $mach

### analysis: Port 80 - HTTP

Despite not getting substantial results from Nikto or Gobuster, the Nmap scan resulted in a version number for Nostromo - 1.9.6. Running Searchsploit against this particular version provided a RCE entry on ExploitDB. This exploit required the following syntax to appropriately work I was able to test this out by running the id command before expanding this to setup and pick up a reverse shell This gave me an initial shell as www-data and I needed to pivot laterally to find a legitimate user to pr

Documented artifact:
Usage: python exploit.py

### analysis: Port 80 - HTTP (command 2)

Despite not getting substantial results from Nikto or Gobuster, the Nmap scan resulted in a version number for Nostromo - 1.9.6. Running Searchsploit against this particular version provided a RCE entry on ExploitDB. This exploit required the following syntax to appropriately work I was able to test this out by running the id command before expanding this to setup and pick up a reverse shell This gave me an initial shell as www-data and I needed to pivot laterally to find a legitimate user to pr

Documented artifact:
www-data@traverxec:/$ cd /home/david/public_www
www-data@traverxec:/home/david/public_www$ ls
index.html  protected-file-area
www-data@traverxec:/home/david/public_www$ cd protected-file-area/
www-data@traverxec:/home/david/public_www/protected-file-area$ ls
backup-ssh-identity-files.tgz

### analysis: Port 80 - HTTP (command 3)

Despite not getting substantial results from Nikto or Gobuster, the Nmap scan resulted in a version number for Nostromo - 1.9.6. Running Searchsploit against this particular version provided a RCE entry on ExploitDB. This exploit required the following syntax to appropriately work I was able to test this out by running the id command before expanding this to setup and pick up a reverse shell This gave me an initial shell as www-data and I needed to pivot laterally to find a legitimate user to pr

```bash
wget http://david:Nowonly4me@$machine_IP/~david/protected-file-area/backup-ssh-identity-files.tgz
```

### privilege_escalation: Privilege Escalation

In this case I was not able to run sudo -l as a quick win and I don't believe that David is in the sudoers group in any case. However, running Linpeas again showed that the /bin directory had an interesting script present This explains how journalctl is being run as root. I refer to the GTFO Bins entry for journalctl which explains how this can be bypassed. Interestingly, I am unable to run this and get less as my terminal is too big. As a workaround, I opened a new vertical terminal to sort thi

Documented artifact:
#!/bin/bash

cat /home/david/bin/server-stats.head
echo "Load: `/usr/bin/uptime`"
echo " "
echo "Open nhttpd sockets: `/usr/bin/ss -H sport = 80 | /usr/bin/wc -l`"
echo "Files in the docroot: `/usr/bin/find /var/nostromo/htdocs/ | /usr/bin/wc -l`"
echo " "
echo "Last 5 journal log lines:"
/usr/bin/sudo /usr/bin/journalctl -n5 -unostromo.service | /usr/bin/cat

**Expected:** showed that the /bin directory had an interesting script present This explains how journalctl is being run as root.

## Source

- Repository: `darth-web/HackTheBox`
- Path: `Traverxec/Readme.md`
- Commit: `6b3727180d967815cad4c88509526ae037cb87e2`
- URL: https://github.com/darth-web/HackTheBox/blob/6b3727180d967815cad4c88509526ae037cb87e2/Traverxec/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
