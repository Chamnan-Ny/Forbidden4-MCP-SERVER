# Reconnaissance

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-458A14AFA87132F8`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/HackTheBox/Busqueda/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/Busqueda/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** CTFs
**Difficulty:** 

## Description

nmap -sC -sV {target_ip} We can add searcher.htb to /etc/hosts to see the website On the bottom of the website, it says "Powered by Flask and Searchor 2.4.0" It seems that Searchor 2.4.0 is vulnerable to command injection

## Concept

nmap -sC -sV {target_ip} We can add searcher.htb to /etc/hosts to see the website On the bottom of the website, it says "Powered by Flask and Searchor 2.4.0" It seems that Searchor 2.4.0 is vulnerable to command injection

## Objective

Reproduce the documented solution for Reconnaissance and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap

## Tools

nmap, netcat, python, file, git, docker

## Phases

### analysis: nmap

nmap -sC -sV {target_ip} We can add searcher.htb to /etc/hosts to see the website On the bottom of the website, it says "Powered by Flask and Searchor 2.4.0" It seems that Searchor 2.4.0 is vulnerable to command injection

**Expected:** Starting Nmap 7.93 ( https://nmap.org ) at 2023-04-18 21:12 EDT
Nmap scan report for {target_ip}
Host is up (0.055s latency).
Not shown: 998 closed tcp ports (conn-refused)
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 8.9p1 Ubuntu 3ubuntu0.1 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   256 4fe3a667a227f9118dc30ed773a02c28 (ECDSA)
|_  256 816e78766b8aea7d1babd436b7f8ecc4 (ED25519)
80/tcp open  http    Apache httpd 2.4.52
|_http-title: Did not follow redirect to http://searcher.htb/
|_http-server-header: Apache/2.4.52 (Ubuntu)
Service Info: Host: searcher.htb; OS: Linux; CPE: cpe:/o:linux:linux_kernel

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/HackTheBox/Busqueda/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/Busqueda/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
