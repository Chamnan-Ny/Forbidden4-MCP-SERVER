# Basic-Pentesting - TryHackMe writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9FB2B0BB9823E9F5`
> Repository: Esther7171/TryHackMe-Walkthroughs
> Original path: Room/Basic-Pentesting/readme.md
> Source: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/Basic-Pentesting/readme.md
> License: BSD
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

In these set of tasks you'll learn the following: brute forcing hash cracking service enumeration Linux Enumeration The main goal here is to learn as much as possible. Make sure you are connected to our network using your OpenVPN configuration file. Credits to Josiah Pierce from Vulnhub.

## Concept

In these set of tasks you'll learn the following: brute forcing hash cracking service enumeration Linux Enumeration The main goal here is to learn as much as possible. Make sure you are connected to our network using your OpenVPN configuration file. Credits to Josiah Pierce from Vulnhub.

## Objective

Reproduce the documented solution for Basic-Pentesting - TryHackMe writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Deploy the machine and connect to our network
- Find the services exposed by the machine
- What is the name of the hidden directory on the web server(enter name without /)?
- User brute-forcing to find the username & password

## Tools

nmap, python, file, john, hydra, smbclient

## Phases

### analysis: Deploy the machine and connect to our network

Perform the documented Deploy the machine and connect to our network step.

**Expected:** No answer needed

### analysis: Find the services exposed by the machine

Perform the documented Find the services exposed by the machine step.

**Expected:** No answer needed

### analysis: What is the name of the hidden directory on the web server(enter name without /)?

Perform the documented What is the name of the hidden directory on the web server(enter name without /)? step.

**Expected:** development

### analysis: User brute-forcing to find the username & password

Perform the documented User brute-forcing to find the username & password step.

**Expected:** No answer needed

### analysis: What is the username?

Perform the documented What is the username? step.

**Expected:** jan

### analysis: What is the password?

Perform the documented What is the password? step.

**Expected:** armando

### analysis: What service do you use to access the server(answer in abbreviation in all caps)?

Perform the documented What service do you use to access the server(answer in abbreviation in all caps)? step.

```bash
SSH
```

### privilege_escalation: Enumerate the machine to find any vectors for privilege escalation

Perform the documented Enumerate the machine to find any vectors for privilege escalation step.

**Expected:** No answer needed

### analysis: What is the name of the other user you found(all lower case)?

Perform the documented What is the name of the other user you found(all lower case)? step.

**Expected:** kay

### analysis: If you have found another user, what can you do with this information?

Perform the documented If you have found another user, what can you do with this information? step.

**Expected:** No answer needed

### analysis: What is the final password you obtain?

Perform the documented What is the final password you obtain? step.

**Expected:** heresareallystrongpasswordthatfollowsthepasswordpolicy$$

### enumeration: Enumeration

Perform the documented Enumeration step.

```bash
sudo nmap {target_ip} -sV -p- -A -sS -T4
Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-04-04 21:36 IST
Nmap scan report for {target_ip}
Host is up (0.17s latency).
Not shown: 65529 closed tcp ports (reset)
PORT     STATE SERVICE     VERSION
22/tcp   open  ssh         OpenSSH 7.2p2 Ubuntu 4ubuntu2.4 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|   2048 db:45:cb:be:4a:8b:71:f8:e9:31:42:ae:ff:f8:45:e4 (RSA)
|   256 09:b9:b9:1c:e0:bf:0e:1c:6f:7f:fe:8e:5f:20:1b:ce (ECDSA)
|_  256 a5:68:2b:22:5f:98:4a:62:21:3d:a2:e2:c5:a9:f7:c2 (ED25519)
80/tcp   open  http        Apache httpd 2.4.18 ((Ubuntu))
|_http-title: Site doesn't have a title (text/html).
|_http-server-header: Apache/2.4.18 (Ubuntu)
139/tcp  open  netbios-ssn Samba smbd 3.X - 4.X (workgroup: WORKGROUP)
445/tcp  open  netbios-ssn Samba smbd 4.3.11-Ubuntu (workgroup: WORKGROUP)
8009/tcp open  ajp13       Apache Jserv (Protocol v1.3)
| ajp-methods:
|_  Supported methods: GET HEAD POST OPTIONS
8080/tcp open  http        Apache Tomcat 9.0.7
|_http-favicon: Apache Tomcat
|_http-title: Apache Tomcat/9.0.7
Device type: general purpose
Running: Linux 5.X
OS CPE: cpe:/o:linux:linux_kernel:5.4
OS details: Linux 5.4
Network Distance: 5 hops
Service Info: Host: BASIC2; OS: Linux; CPE: cpe:/o:linux:linux_kernel

Host script results:
| smb-os-discovery:
|   OS: Windows 6.1 (Samba 4.3.11-Ubuntu)
|   Computer name: basic2
|   NetBIOS computer name: BASIC2\x00
|   Domain name: \x00
|   FQDN: basic2
|_  System time: 2024-04-04T12:16:59-04:00
|_nbstat: NetBIOS name: BASIC2, NetBIOS user: , NetBIOS MAC:  (unknown)
| smb-security-mode:
|   account_used: guest
|   authentication_level: user
|   challenge_response: supported
|_  message_signing: disabled (dangerous, but default)
| smb2-security-mode:
|   3:1:1:
|_    Message signing enabled but not required
| smb2-time:
|   date: 2024-04-04T16:16:59
|_  start_date: N/A
|_clock-skew: mean: 1h20m00s, deviation: 2h18m34s, median: 0s

TRACEROUTE (using port 23/tcp)
HOP RTT       ADDRESS
1   33.51 ms  {target_ip}
2   ... 4
5   174.68 ms {target_ip}
```

## Source

- Repository: `Esther7171/TryHackMe-Walkthroughs`
- Path: `Room/Basic-Pentesting/readme.md`
- Commit: `138c0c2c34de41237df1170ed20b355e15193173`
- URL: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/Basic-Pentesting/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
