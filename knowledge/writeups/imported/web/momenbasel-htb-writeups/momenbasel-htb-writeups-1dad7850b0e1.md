# How to Approach Any HTB Machine

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC7900B4DC863F6D`
> Repository: momenbasel/htb-writeups
> Original path: resources/methodology/machine-approach.md
> Source: https://github.com/momenbasel/htb-writeups/blob/a3a1efa73e3a935bc423941ac622fde48475b6c6/resources/methodology/machine-approach.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Hack The Box
**Difficulty:** 

## Description

1. Known CVE - searchsploit, Google the exact version 2. Default/weak credentials - admin:admin, admin:password 3. Injection - SQLi, command injection, SSTI in input fields 4. File upload - Try to upload a shell 5. LFI/SSRF - Read files, access internal services 6. Custom exploitation - Unique to the application

## Concept

1. Known CVE - searchsploit, Google the exact version 2. Default/weak credentials - admin:admin, admin:password 3. Injection - SQLi, command injection, SSTI in input fields 4. File upload - Try to upload a shell 5. LFI/SSRF - Read files, access internal services 6. Custom exploitation - Unique to the application

## Objective

Reproduce the documented solution for How to Approach Any HTB Machine and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

nmap, gobuster, netcat, python, file, hashcat, smbclient, crackmapexec, impacket, evil-winrm

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
# Quick scan
rustscan -a 10.10.10.X -- -sC -sV -oA nmap/initial

# Full port scan
nmap -p- --min-rate 10000 -oA nmap/allports 10.10.10.X

# Detailed scan on found ports
nmap -p 22,80,443 -sC -sV -oA nmap/detailed 10.10.10.X

# UDP scan (top 20)
sudo nmap -sU --top-ports 20 -oA nmap/udp 10.10.10.X
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
# 1. Technology fingerprint
whatweb http://10.10.10.X

# 2. Directory enumeration
gobuster dir -u http://10.10.10.X -w /usr/share/seclists/Discovery/Web-Content/raft-medium-directories.txt -t 50

# 3. Check for subdomains/vhosts
gobuster vhost -u http://domain.htb -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt --append-domain

# 4. Manual browsing
# - View page source
# - Check /robots.txt, /sitemap.xml
# - Look at cookies, headers
# - Check for comments in source
# - Try default credentials on login pages

# 5. If CMS detected
# WordPress: wpscan --url http://domain.htb -e ap,at,u
# Joomla: joomscan -u http://domain.htb
# Drupal: droopescan scan drupal -u http://domain.htb
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
nxc smb 10.10.10.X -u '' -p '' --shares
nxc smb 10.10.10.X -u 'guest' -p '' --shares
smbclient -N -L //10.10.10.X
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
# Null session user enum
nxc smb 10.10.10.X -u '' -p '' --rid-brute
# Kerbrute user enum
kerbrute userenum -d domain.htb --dc 10.10.10.X users.txt
# AS-REP Roasting (if you have usernames)
impacket-GetNPUsers domain.htb/ -usersfile users.txt -format hashcat
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
# Set up listener
rlwrap nc -lvnp 4444

# Execute reverse shell via the vulnerability
# See: reverse-shells.md

# Upgrade to interactive shell immediately
python3 -c 'import pty; pty.spawn("/bin/bash")'
# Ctrl+Z
stty raw -echo; fg
export TERM=xterm
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
# Check who you are
id
whoami
hostname
ip a
```

## Source

- Repository: `momenbasel/htb-writeups`
- Path: `resources/methodology/machine-approach.md`
- Commit: `a3a1efa73e3a935bc423941ac622fde48475b6c6`
- URL: https://github.com/momenbasel/htb-writeups/blob/a3a1efa73e3a935bc423941ac622fde48475b6c6/resources/methodology/machine-approach.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
