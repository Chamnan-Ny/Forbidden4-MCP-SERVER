# Recon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-409AD200FD5CE71B`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/HackTheBox/Optimum/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/Optimum/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** CTFs
**Difficulty:** 

## Description

nmap -sC -sV {target_ip} -o Optimum.nmap When we look on the website, we can see a link to HttpFileServer 2.3, which takes us to Rejetto's website

## Concept

nmap -sC -sV {target_ip} -o Optimum.nmap When we look on the website, we can see a link to HttpFileServer 2.3, which takes us to Rejetto's website

## Objective

Reproduce the documented solution for Recon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap
- 1. Manual

## Tools

nmap, netcat, python, file, radare2

## Phases

### analysis: nmap

nmap -sC -sV {target_ip} -o Optimum.nmap When we look on the website, we can see a link to HttpFileServer 2.3, which takes us to Rejetto's website

**Expected:** Starting Nmap 7.80 ( https://nmap.org ) at 2020-11-23 18:54 EST
Nmap scan report for {target_ip}
Host is up (0.051s latency).
Not shown: 999 filtered ports
PORT   STATE SERVICE VERSION
80/tcp open  http    HttpFileServer httpd 2.3
|_http-server-header: HFS 2.3
|_http-title: HFS /
Service Info: OS: Windows; CPE: cpe:/o:microsoft:windows

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 14.78 seconds

### analysis: 1. Manual

When we look up the server name, we can see that it allows for remote code execution. Look here for reference Apparently the webapp does a regex on inputs to remove any syntax that might indicate a command However, we can bypass that by using a nullbyte (%00), which ends the line Looking at the rejetto commands list we can see that we can run commands with {.exec|.} Let's try to upload a reverse shell Run searchsploit -m searchsploit -m windows/remote/39161.py to download the exploit The program

**Expected:** Host Name:                 OPTIMUM
OS Name:                   Microsoft Windows Server 2012 R2 Standard
OS Version:                6.3.9600 N/A Build 9600
OS Manufacturer:           Microsoft Corporation
OS Configuration:          Standalone Server
OS Build Type:             Multiprocessor Free
Registered Owner:          Windows User
Registered Organization:   
Product ID:                00252-70000-00000-AA535
Original Install Date:     18/3/2017, 1:51:36 ��
System Boot Time:          30/11/2020, 1:12:08 ��
System Manufacturer:       VMware, Inc.
System Model:              VMware Virtual Platform
System Type:               x64-based PC
Processor(s):              1 Processor(s) Installed.
                           [01]: AMD64 Family 23 Model 1 Stepping 2 AuthenticAMD ~2000 Mhz
BIOS Version:              Phoenix Technologies LTD 6.00, 12/12/2018
Windows Directory:         C:\Windows
System Directory:          C:\Windows\system32
Boot Device:               \Device\HarddiskVolume1
System
...
[+] Looking for AutoLogon credentials
    Some AutoLogon credentials were found!!
    DefaultUserName               :  kostas
    DefaultPassword               :  kdeEjDowkS*
...
[E] MS16-032: Se

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/HackTheBox/Optimum/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/Optimum/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
