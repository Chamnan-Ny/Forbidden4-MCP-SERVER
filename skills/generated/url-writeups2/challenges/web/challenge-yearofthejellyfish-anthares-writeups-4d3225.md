---
id: challenge-yearofthejellyfish-anthares-writeups-4d3225
name: YearOfTheJellyfish - Anthares WriteUps
description: > Source: https://anthares101.com/TryHackMe%21/YearOfTheJellyfish/ # YearOfTheJellyfish [ ](/assets/resources/TryHackMe!/YearOfTheJellyfish-resources.zip "Download resources")
category: web
triggers: [yearofthejellyfish - anthares writeups, web, yearofthejellyfish, anthares, writeups]
tools: [curl]
artifacts: [.zip, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-1eeee7eb31f0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# YearOfTheJellyfish - Anthares WriteUps

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-1eeee7eb31f0.json` (`TECH-802886D50FB3DACE`)
**Source validation:** `imported`

## When to use

- YearOfTheJellyfish - Anthares WriteUps
- web

## Steps

### 1. Let's start enumerating

First as always i ran `nmap` to check for open ports: # Nmap 7.91 scan initiated Sat Apr 24 12:30:03 2021 as: nmap -sC -sV -oN nmapScan.txt <MACHINE_IP> Nmap scan report for ec2-<MACHINE_IP>.eu-west-1.compute.amazonaws.com (<MACHINE_IP>) Host is up (0.043s latency). Not shown: 995 filtered ports PORT STATE SERVICE VERSION 21/tcp open ftp vsftpd 3.0.3 22/tcp open ssh OpenSSH 5.9p1 Debian 5ubuntu1.4 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: |_ 2048 46:b2:81:be:e0:bc:a7:86:39:39:82:5b:bf:e5:65:58 (RSA) 80/tcp open http Apache httpd 2.4.29 |_http-server-header: Apache/2.4.29 (Ubuntu) |_http-title: Did not follow redirect to https://robyns-petshop.thm/ 443/tcp open ssl/http Apache httpd 2.4.29

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Last thing

After getting root access i tried some things and i got a proper reverse shell, a bit late but hey at least i got it. The problem was an egress firewall, i just had to put netcat to listen in the 443 port (Remember to use your THM VPN IP to connect from the target machine to yours). I have to say that im pretty stuppid because in part i knew i could use `curl` and `wget` to get for example `google.com` but i think i just got obsessed with the box and wasn't really thinking clearly. At least i got a new tool, not perfect but works. Also i should use `searchexploit` more, can be faster than Google.

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
