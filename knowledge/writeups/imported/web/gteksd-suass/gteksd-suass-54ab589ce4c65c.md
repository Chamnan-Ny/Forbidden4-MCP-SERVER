# Basic Pentesting - This is a machine that allows you to practise web app hacking and privilege escalation - Walkthrough!!!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-940F639F7D8A5A0E`
> Repository: GTekSD/SUASS
> Original path: CTF-Labs/TryHackMe/Basic_Pentesting.md
> Source: https://github.com/GTekSD/SUASS/blob/3b34d746d7d4b257c1a040763e0c6d3611decd3d/CTF-Labs/TryHackMe/Basic_Pentesting.md#walkthrough
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The target is on i need to scan nmap

## Concept

The target is on i need to scan nmap

## Objective

Apply the documented Walkthrough!!! technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The target is on i need to scan nmap
- Walkthrough!!!

## Tools

nmap, file, hydra, smbclient

## Phases

### analysis: Recognize Walkthrough!!!

The target is on i need to scan nmap

### exploitation: Walkthrough!!!

Apply the documented walkthrough!!! technique with challenge-specific parameters and inspect the result.

```bash
nmap -sC -sV -p- {target_ip}
```

### analysis: Walkthrough!!! (implementation 2)

Apply the documented walkthrough!!! technique with challenge-specific parameters and inspect the result.

**Expected:** ┌──(gteksd㉿PHENTHESTER)-[~]
└─$ sudo nmap {target_ip}
[sudo] password for gteksd: 
Starting Nmap 7.94 ( https://nmap.org ) at 2023-10-18 16:11 IST
Nmap scan report for {target_ip}
Host is up (0.15s latency).
Not shown: 994 closed tcp ports (reset)
PORT     STATE SERVICE
22/tcp   open  ssh
80/tcp   open  http
139/tcp  open  netbios-ssn
445/tcp  open  microsoft-ds
8009/tcp open  ajp13
8080/tcp open  http-proxy

Nmap done: 1 IP address (1 host up) scanned in 2.38 seconds

### analysis: Walkthrough!!! (implementation 3)

Apply the documented walkthrough!!! technique with challenge-specific parameters and inspect the result.

**Expected:** ┌──(gteksd㉿PHENTHESTER)-[~]
└─$ sudo nmap -sC -sV -p 22,80,139,445,8009,8080 {target_ip}
[sudo] password for gteksd: 
Starting Nmap 7.94 ( https://nmap.org ) at 2023-10-18 16:16 IST
Nmap scan report for {target_ip}
Host is up (0.21s latency).

PORT     STATE SERVICE     VERSION
22/tcp   open  ssh         OpenSSH 7.2p2 Ubuntu 4ubuntu2.4 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   2048 db:45:cb:be:4a:8b:71:f8:e9:31:42:ae:ff:f8:45:e4 (RSA)
|   256 09:b9:b9:1c:e0:bf:0e:1c:6f:7f:fe:8e:5f:20:1b:ce (ECDSA)
|_  256 a5:68:2b:22:5f:98:4a:62:21:3d:a2:e2:c5:a9:f7:c2 (ED25519)
80/tcp   open  http        Apache httpd 2.4.18 ((Ubuntu))
|_http-server-header: Apache/2.4.18 (Ubuntu)
|_http-title: Site doesn't have a title (text/html).
139/tcp  open  netbios-ssn Samba smbd 3.X - 4.X (workgroup: WORKGROUP)
445/tcp  open  @���U      Samba smbd 4.3.11-Ubuntu (workgroup: WORKGROUP)
8009/tcp open  ajp13       Apache Jserv (Protocol v1.3)
| ajp-methods: 
|_  Supported methods: GET HEAD POST OPTIONS
8080/tcp open  http        Apache Tomcat 9.0.7
|_http-favicon: Apache Tomcat
|_http-open-proxy: Proxy might be redirecting requests
|_http-title: Apache Tomcat/9.0.7
Service Info: Host: BASIC2; OS: Linux;

## Source

- Repository: `GTekSD/SUASS`
- Path: `CTF-Labs/TryHackMe/Basic_Pentesting.md`
- Commit: `3b34d746d7d4b257c1a040763e0c6d3611decd3d`
- URL: https://github.com/GTekSD/SUASS/blob/3b34d746d7d4b257c1a040763e0c6d3611decd3d/CTF-Labs/TryHackMe/Basic_Pentesting.md#walkthrough
- Source: https://github.com/GTekSD/SUASS/blob/3b34d746d7d4b257c1a040763e0c6d3611decd3d/CTF-Labs/TryHackMe/Basic_Pentesting.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
