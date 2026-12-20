# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2C58130EC0FA072`
> Repository: psechoPATH/Tryhackme-Writeup
> Original path: Frank_&_Herby_make_an_app.md
> Source: https://github.com/psechoPATH/Tryhackme-Writeup/blob/22b348e8c79bd1af6a9746f353f40c2ad3908469/Frank_&_Herby_make_an_app.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

1- What port has a webpage frank was able to stand up? 2- What did frank leave exposed on the site? 3- user flag 4- root flag Enumeration:

## Concept

1- What port has a webpage frank was able to stand up? 2- What did frank leave exposed on the site? 3- user flag 4- root flag Enumeration:

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

nmap, strings, file, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:**   ~/THM/frank with root@ubuntu
❯ rustscan {target_ip} 
.----. .-. .-. .----..---. .----. .---. .--. .-. .-.
| {} }| { } |{ {__ {_ _}{ {__ / ___} / {} \ | `| |
| .-. \| {_} |.-._} } | | .-._} }\ }/ /\ \| |\ |
`-' `-'`-----'`----' `-' `----' `---' `-' `-'`-' `-'
Faster Nmap scanning with Rust.
________________________________________
: https://discord.gg/GFrQsGy :
: https://github.com/RustScan/RustScan :
 --------------------------------------
😵 https://admin.tryhackme.com

[~] The config file is expected to be at "/root/.config/rustscan/config.toml"
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
[!] Your file limit is very small, which negatively impacts RustScan's speed. Use the Docker image, or up the Ulimit with '--ulimit 5000'. 
Open {target_ip}:22
Open {target_ip}:3000
Open {target_ip}:10255
Open {target_ip}:10259
Open {target_ip}:10257
Open {target_ip}:10250
Open {target_ip}:16443
Open {target_ip}:25000
Open {target_ip}:31337
Open {target_ip}:32000

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:**   ~/THM/frank took  1m 17s with root@ubuntu
❯ nmap -sV -sC -Pn -n -A -p 22,3000,10255,10259,10257,10250,16443,25000,31337,32000 {target_ip} 
Host discovery disabled (-Pn). All addresses will be marked 'up' and scan times will be slower.
Starting Nmap 7.91 ( https://nmap.org ) at 2021-11-03 18:12 CET
Stats: 0:01:12 elapsed; 0 hosts completed (1 up), 1 undergoing Service Scan
Service scan Timing: About 70.00% done; ETC: 18:14 (0:00:30 remaining)
Nmap scan report for {target_ip}
Host is up (0.31s latency).

PORT STATE SERVICE VERSION
22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.2 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
| 3072 64:79:10:0d:72:67:23:80:4a:1a:35:8e:0b:ec:a1:89 (RSA)
| 256 3b:0e:e7:e9:a5:1a:e4:c5:c7:88:0d:fe:ee:ac:95:65 (ECDSA)
|_ 256 d8:a7:16:75:a7:1b:26:5c:a9:2e:3f:ac:c0:ed:da:5c (ED25519)
3000/tcp open ppp?
| fingerprint-strings: 
| GetRequest: 
| HTTP/1.1 200 OK
| X-XSS-Protection: 1
| X-Content-Type-Options: nosniff
| X-Frame-Options: sameorigin
| Content-Security-Policy: default-src 'self' ; connect-src *; font-src 'self' data:; frame-src *; img-src * data:; media-src * data:; script-src 'self' 'unsafe-eval' ; style-src 'self' 'unsafe-inline' 
| X-Instan

## Source

- Repository: `psechoPATH/Tryhackme-Writeup`
- Path: `Frank_&_Herby_make_an_app.md`
- Commit: `22b348e8c79bd1af6a9746f353f40c2ad3908469`
- URL: https://github.com/psechoPATH/Tryhackme-Writeup/blob/22b348e8c79bd1af6a9746f353f40c2ad3908469/Frank_&_Herby_make_an_app.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
