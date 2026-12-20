# Recon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-006E3AFA897E95C8`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/HackTheBox/Devel/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/Devel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTFs
**Difficulty:** 

## Description

nmap -sC -sV {target_ip} -oN Devel.nmap Connecting to it with ftp {target_ip} shows us that its pretty much only the website's home directory (which looks pretty empty) There's pretty much no reason to do a directory scan because of this However, we can upload files to this webserver (and then execute them if there is code uploaded) There's a website running on http

## Concept

nmap -sC -sV {target_ip} -oN Devel.nmap Connecting to it with ftp {target_ip} shows us that its pretty much only the website's home directory (which looks pretty empty) There's pretty much no reason to do a directory scan because of this However, we can upload files to this webserver (and then execute them if there is code uploaded) There's a website running on http

## Objective

Reproduce the documented solution for Recon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap

## Tools

nmap, netcat, python, file

## Phases

### analysis: nmap

nmap -sC -sV {target_ip} -oN Devel.nmap Connecting to it with ftp {target_ip} shows us that its pretty much only the website's home directory (which looks pretty empty) There's pretty much no reason to do a directory scan because of this However, we can upload files to this webserver (and then execute them if there is code uploaded) There's a website running on http

**Expected:** Starting Nmap 7.80 ( https://nmap.org ) at 2020-11-25 21:55 EST
Nmap scan report for {target_ip}
Host is up (0.052s latency).
Not shown: 998 filtered ports
PORT   STATE SERVICE VERSION
21/tcp open  ftp     Microsoft ftpd
| ftp-anon: Anonymous FTP login allowed (FTP code 230)
| 03-18-17  01:06AM                 aspnet_client
| 03-17-17  04:37PM                  689 iisstart.htm
|_03-17-17  04:37PM               184946 welcome.png
| ftp-syst: 
|_  SYST: Windows_NT
80/tcp open  http    Microsoft IIS httpd 7.5
| http-methods: 
|_  Potentially risky methods: TRACE
|_http-server-header: Microsoft-IIS/7.5
|_http-title: IIS7
Service Info: OS: Windows; CPE: cpe:/o:microsoft:windows

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 16.37 seconds

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/HackTheBox/Devel/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/Devel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
