# Reconnaissance

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F12603CC1B4580EC`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/ProvingGrounds/InfosecPrep/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/ProvingGrounds/InfosecPrep/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTFs
**Difficulty:** 

## Description

nmap -sC -sV {target_ip} The page has the following contents: If we base64 decode the contents in the file, we get an ssh private key: The website says the only user on the account is oscp Thus, we can set the permissions for the private key and ssh oscp@{target_ip} -i We get a flag in local.txt

## Concept

nmap -sC -sV {target_ip} The page has the following contents: If we base64 decode the contents in the file, we get an ssh private key: The website says the only user on the account is oscp Thus, we can set the permissions for the private key and ssh oscp@{target_ip} -i We get a flag in local.txt

## Objective

Reproduce the documented solution for Reconnaissance and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap
- nmap (command 2)
- nmap (command 3)

## Tools

nmap, file

## Phases

### analysis: nmap

nmap -sC -sV {target_ip} The page has the following contents: If we base64 decode the contents in the file, we get an ssh private key: The website says the only user on the account is oscp Thus, we can set the permissions for the private key and ssh oscp@{target_ip} -i We get a flag in local.txt

```bash
Nmap scan report for {target_ip}
Host is up (0.0011s latency).
Not shown: 998 closed tcp ports (conn-refused)
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 8.2p1 Ubuntu 4ubuntu0.1 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|   3072 91ba0dd43905e31355578f1b4690dbe4 (RSA)
|   256 0f35d1a131f2f6aa75e81701e71ed1d5 (ECDSA)
|_  256 aff153ea7b4dd7fad8de0df228fc86d7 (ED25519)
80/tcp open  http    Apache httpd 2.4.41 ((Ubuntu))
|_http-server-header: Apache/2.4.41 (Ubuntu)
| http-robots.txt: 1 disallowed entry
|_/secret.txt
|_http-title: OSCP Voucher &#8211; Just another WordPress site
|_http-generator: WordPress 5.4.2
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel
```

### analysis: nmap (command 2)

nmap -sC -sV {target_ip} The page has the following contents: If we base64 decode the contents in the file, we get an ssh private key: The website says the only user on the account is oscp Thus, we can set the permissions for the private key and ssh oscp@{target_ip} -i We get a flag in local.txt

Documented artifact:
Heya! Welcome to the hunt.

In order to enter the give away, you must obtain the root flag located in /root/. Once you?ve obtained the flag, message the TryHarder bot with the command !flag . It will then validate the flag for verification. Should it be incorrect, it will let you know. If it?s correct, you will be given a new role on the server where you can chat with others in a private channel. Once you?ve received the role you are entered into the give away!

You must be a member of the server in order to use the command above.

For those downloading this box off vulnhub at a later time, the command above will no longer be available.

Oh yea! Almost forgot the only user on this box is ?oscp?.

A big thank you to Offensive Security for providing the voucher.

Happy Hunting

-FalconSpy & InfoSec Prep Discord Server

( https://discord.gg/RRgKaep )

### analysis: nmap (command 3)

nmap -sC -sV {target_ip} The page has the following contents: If we base64 decode the contents in the file, we get an ssh private key: The website says the only user on the account is oscp Thus, we can set the permissions for the private key and ssh oscp@{target_ip} -i We get a flag in local.txt

Documented artifact:
-----BEGIN OPENSSH PRIVATE KEY-----
b3BlbnNzaC1rZXktdjEAAAAABG5vbmUAAAAEbm9uZQAAAAAAAAABAAABlwAAAAdzc2gtcn
NhAAAAAwEAAQAAAYEAtHCsSzHtUF8K8tiOqECQYLrKKrCRsbvq6iIG7R9g0WPv9w+gkUWe
IzBScvglLE9flolsKdxfMQQbMVGqSADnYBTavaigQekue0bLsYk/rZ5FhOURZLTvdlJWxz
bIeyC5a5F0Dl9UYmzChe43z0Do0iQw178GJUQaqscLmEatqIiT/2FkF+AveW3hqPfbrw9v
A9QAIUA3ledqr8XEzY//Lq0+sQg/pUu0KPkY18i6vnfiYHGkyW1SgryPh5x9BGTk3eRYcN
w6mDbAjXKKCHGM+dnnGNgvAkqT+gZWz/Mpy0ekauk6NP7NCzORNrIXAYFa1rWzaEtypHwY
kCEcfWJJlZ7+fcEFa5B7gEwt/aKdFRXPQwinFliQMYMmau8PZbPiBIrxtIYXy3MHcKBIsJ
0HSKv+HbKW9kpTL5OoAkB8fHF30ujVOb6YTuc1sJKWRHIZY3qe08I2RXeExFFYu9oLug0d
tHYdJHFL7cWiNv4mRyJ9RcrhVL1V3CazNZKKwraRAAAFgH9JQL1/SUC9AAAAB3NzaC1yc2
EAAAGBALRwrEsx7VBfCvLYjqhAkGC6yiqwkbG76uoiBu0fYNFj7/cPoJFFniMwUnL4JSxP
X5aJbCncXzEEGzFRqkgA52AU2r2ooEHpLntGy7GJP62eRYTlEWS073ZSVsc2yHsguWuRdA
5fVGJswoXuN89A6NIkMNe/BiVEGqrHC5hGraiIk/9hZBfgL3lt4aj3268PbwPUACFAN5Xn
aq/FxM2P/y6tPrEIP6VLtCj5GNfIur534mBxpMltUoK8j4ecfQRk5N3kWHDcOpg2wI1yig
hxjPnZ5xjYLwJKk/oGVs/zKctHpGrpOjT+zQszkTayFwGBWta1s2hLcqR8GJAhHH1iSZWe
/n3BBWuQe4BMLf2inRUVz0MIpxZYkDGDJmrvD2Wz4gSK8bSGF8tzB3CgSLCdB0ir/h2ylv
ZKUy+TqAJAfHxxd9Lo1Tm+mE7nNbCSlkRyGWN6ntPCNkV3hMRRWLvaC7oNHbR2HSRxS+3F
ojb+Jkcif

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/ProvingGrounds/InfosecPrep/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/ProvingGrounds/InfosecPrep/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
