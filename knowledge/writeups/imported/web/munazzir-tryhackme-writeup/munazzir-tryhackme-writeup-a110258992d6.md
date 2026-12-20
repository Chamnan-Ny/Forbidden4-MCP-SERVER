# Web Flag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7CF54C06C44CA5F6`
> Repository: munazzir/Tryhackme-Writeup
> Original path: Different-CTF.md
> Source: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Different-CTF.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Different CTF.md
**Difficulty:** 

## Description

DIFFERENT CTF ============= Starting with initial nmap scan for available services. nmap --min-rate 300 -Pn -A -oN initial adana.thm

## Concept

DIFFERENT CTF ============= Starting with initial nmap scan for available services. nmap --min-rate 300 -Pn -A -oN initial adana.thm

## Objective

Reproduce the documented solution for Web Flag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

nmap, gobuster, file, steghide, cyberchef, ltrace

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
Nmap scan report for adana.thm ({target_ip})
Host is up (0.22s latency).
Not shown: 998 closed ports
PORT   STATE SERVICE VERSION
21/tcp open  ftp     vsftpd 3.0.3
80/tcp open  http    Apache httpd 2.4.29 ((Ubuntu))
|_http-generator: WordPress 5.6
|_http-server-header: Apache/2.4.29 (Ubuntu)
|_http-title: Hello World &#8211; Just another WordPress site
Service Info: OS: Unix
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** FTP-LOGIN
USER: hakanftp
PASS: 12***********

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
find / -user root -perm /4000 2>/dev/null
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
00000000  FF D8 FF E0  00 10 4A 46   49 46 00 01  01 01 00 60                          
00000010  00 60 00 00  FF E1 00 78   45 78 69 66  00 00 4D 4D           
00000020  FE E9 9D 3D  79 18 5F FC   82 6D DF 1C  69 AC C2 75           
00000030  00 00 00 56  03 01 00 05   00 00 00 01  00 00 00 68              
00000040  03 03 00 01  00 00 00 01   00 00 00 00  51 10 00 01                              
00000050  00 00 00 01  01 00 00 00   51 11 00 04  00 00 00 01

## Source

- Repository: `munazzir/Tryhackme-Writeup`
- Path: `Different-CTF.md`
- Commit: `f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e`
- URL: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Different-CTF.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
