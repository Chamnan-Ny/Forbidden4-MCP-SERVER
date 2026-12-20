# Recon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84F999C42828A54B`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/TryHackMe/Overpass 3 - Hosting/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/Overpass%203%20-%20Hosting/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** TryHackMe
**Difficulty:** 

## Description

We can look through the website for subdirectories with gobuster: gobuster dir -u http://{target_ip}/ -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -o root.dirs Once we do this, we get a PGP private key and an encrypted file We can add the key to GPG with gpg --import priv.key and can decrypt the file with gpg CustomerDetails.xlsx.gpg Once we open the file with libreoffice CustomerDetails.xlsx, we get the following: ''' ''' In the main webpage, we can see that paradox and muirlandoracle are employees at the company, so we can try their passwords to ssh in

## Concept

We can look through the website for subdirectories with gobuster: gobuster dir -u http://{target_ip}/ -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -o root.dirs Once we do this, we get a PGP private key and an encrypted file We can add the key to GPG with gpg --import priv.key and can decrypt the file with gpg CustomerDetails.xlsx.gpg Once we open the file with libreoffice CustomerDetails.xlsx, we get the following: ''' ''' In the main webpage, we can see that paradox and muirlandoracle are employees at the company, so we can try their passwords to ssh in

## Objective

Reproduce the documented solution for Recon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap
- gobuster

## Tools

nmap, gobuster, file

## Phases

### analysis: nmap

nmap -sC -sV {target_ip} -oN init.nmap

**Expected:** Starting Nmap 7.91 ( https://nmap.org ) at 2021-07-10 02:34 EDT
Nmap scan report for {target_ip}
Host is up (0.17s latency).
Not shown: 997 filtered ports
PORT   STATE SERVICE VERSION
21/tcp open  ftp     vsftpd 3.0.3
22/tcp open  ssh     OpenSSH 8.0 (protocol 2.0)
| ssh-hostkey: 
|   3072 de:5b:0e:b5:40:aa:43:4d:2a:83:31:14:20:77:9c:a1 (RSA)
|   256 f4:b5:a6:60:f4:d1:bf:e2:85:2e:2e:7e:5f:4c:ce:38 (ECDSA)
|_  256 29:e6:61:09:ed:8a:88:2b:55:74:f2:b7:33:ae:df:c8 (ED25519)
80/tcp open  http    Apache httpd 2.4.37 ((centos))
| http-methods: 
|_  Potentially risky methods: TRACE
|_http-server-header: Apache/2.4.37 (centos)
|_http-title: Overpass Hosting
Service Info: OS: Unix

### analysis: gobuster

We can look through the website for subdirectories with gobuster: gobuster dir -u http://{target_ip}/ -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -o root.dirs Once we do this, we get a PGP private key and an encrypted file We can add the key to GPG with gpg --import priv.key and can decrypt the file with gpg CustomerDetails.xlsx.gpg Once we open the file with libreoffice CustomerDetails.xlsx, we get the following: ''' ''' In the main webpage, we can see that paradox and muir

**Expected:** ===============================================================
Gobuster v3.1.0
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:                     http://{target_ip}/
[+] Method:                  GET
[+] Threads:                 10
[+] Wordlist:                /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
[+] Negative Status codes:   404
[+] User Agent:              gobuster/3.1.0
[+] Timeout:                 10s
===============================================================
2021/07/10 02:36:32 Starting gobuster in directory enumeration mode
===============================================================
/backups              (Status: 301) [Size: 236] [--> http://{target_ip}/backups/]

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/TryHackMe/Overpass 3 - Hosting/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/Overpass%203%20-%20Hosting/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
