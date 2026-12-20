# Write Up Apocalyst

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B526B8D32AFB022`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Apocalyst/IceL0rd-Apocalyst.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Apocalyst/IceL0rd-Apocalyst.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

I checked the webpage, but at the home p age I couldn’t find anything useful. I added apocalyst.htb to /etc/hosts Now I went back to the webpage, and now added the IP to /etc/hosts the webpage looks different. After this I started gobuster in order to enumerate the webpage to find files and directories. We are getting a lot of output, and all are 301 error code. gobuster dir -u http://{target_ip}/ -w /usr/share/wordlists/dirbuster/directory-list-2.3- medium.txt

## Concept

I checked the webpage, but at the home p age I couldn’t find anything useful. I added apocalyst.htb to /etc/hosts Now I went back to the webpage, and now added the IP to /etc/hosts the webpage looks different. After this I started gobuster in order to enumerate the webpage to find files and directories. We are getting a lot of output, and all are 301 error code. gobuster dir -u http://{target_ip}/ -w /usr/share/wordlists/dirbuster/directory-list-2.3- medium.txt

## Objective

Reproduce the documented solution for Write Up Apocalyst and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Post-Exploitation

## Tools

nmap, gobuster, wget, netcat, file, steghide

## Phases

### exploitation: Post-Exploitation

After I got user level access to the system I started to run an enumeration script called: lse.sh Resource: https://github.com/diego-treitos/linux-smart-enumeration

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Apocalyst/IceL0rd-Apocalyst.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Apocalyst/IceL0rd-Apocalyst.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
