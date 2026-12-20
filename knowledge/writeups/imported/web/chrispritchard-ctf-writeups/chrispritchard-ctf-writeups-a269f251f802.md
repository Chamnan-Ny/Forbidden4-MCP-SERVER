# The Daily Bugle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD636844E9568169`
> Repository: ChrisPritchard/ctf-writeups
> Original path: tryhackme-rooms/dailybugle.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/dailybugle.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** TryHackMe
**Difficulty:** 

## Description

nmap -p- -sV revealed: So ssh, a web server and mysql/mariadb. A quick check showed that default creds don't work with the remote db, and/or random hosts are not allowed to read it. The homepage of the webserver showed a Joomla site. Running joomscan against it (had to install it on kali) revealed the version as 3.7.0.

## Concept

nmap -p- -sV revealed: So ssh, a web server and mysql/mariadb. A quick check showed that default creds don't work with the remote db, and/or random hosts are not allowed to read it. The homepage of the webserver showed a Joomla site. Running joomscan against it (had to install it on kali) revealed the version as 3.7.0.

## Objective

Reproduce the documented solution for The Daily Bugle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- recon

## Tools

nmap, sqlmap, python, file, hashcat

## Phases

### recon: recon

nmap -p- -sV revealed: So ssh, a web server and mysql/mariadb. A quick check showed that default creds don't work with the remote db, and/or random hosts are not allowed to read it. The homepage of the webserver showed a Joomla site. Running joomscan against it (had to install it on kali) revealed the version as 3.7.0.

**Expected:** Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-29 06:44 UTC
Nmap scan report for ip-10-10-213-186.eu-west-1.compute.internal ({target_ip})
Host is up (0.00076s latency).
Not shown: 65532 closed ports
PORT     STATE SERVICE VERSION
22/tcp   open  ssh     OpenSSH 7.4 (protocol 2.0)
80/tcp   open  http    Apache httpd 2.4.6 ((CentOS) PHP/5.6.40)
3306/tcp open  mysql   MariaDB (unauthorized)
MAC Address: 02:13:6B:1F:86:78 (Unknown)

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 9.84 seconds

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `tryhackme-rooms/dailybugle.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/dailybugle.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
