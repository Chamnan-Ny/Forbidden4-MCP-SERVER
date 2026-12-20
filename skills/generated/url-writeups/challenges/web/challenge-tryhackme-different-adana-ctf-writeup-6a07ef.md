---
id: challenge-tryhackme-different-adana-ctf-writeup-6a07ef
name: Tryhackme Different (Adana) CTF Writeup
description: > Source: https://ruchan0.medium.com/tryhackme-different-ctf-writeup-5472c04b761 [Tryhackme](https://translate.google.com/website?sl=auto&tl=en&hl=en&u=https://medium.com/tag/tryhackme?source%3Dpost_page---header_tags--5472c04b761------------------------------------------) [Ctf Writeup](https://translate.google.com/website?sl=auto&tl=en&hl=en&u=https://medium.com/tag/ctf-writeup?source%3Dpost_page---header_tags--5472c04b761------------------------------------------) [Ctf](https://translate.google.com/website?sl=auto&tl=en&hl=en&u=https://medium.com/tag/ctf?source%3Dpost_page---header_tags--547
category: web
triggers: [tryhackme different adana ctf writeup, tryhackme, web, different, adana, ctf, writeup]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-b080fc8eba76
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Tryhackme Different (Adana) CTF Writeup

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-b080fc8eba76.json` (`TECH-2A692FEA836AAA52`)
**Source validation:** `imported`

## When to use

- Tryhackme Different (Adana) CTF Writeup
- TryHackMe
- web

## Steps

### 1. Description

Hello there We will tend to think different in this room. In fact, we will understand that what we see may not be what we think. And if you go miss the purpose, you will disappear in the room, fall into a rabbit hole.

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Save Host

**Save the host in /etc/hosts file.** Press enter or click to view image in full size

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. Reconnaissance

Press enter or click to view image in full size **Port 21 and Port 80 are open. In FTP, there’s no anonymous login. Let’s try do something on the web page.** **I couldn’t find anything on the web page but a login panel and user named hakanbey01**

**Expected:** Section objective confirmed; continue to the next documented step.

### 4. Web

**Let’s scan directories.** Press enter or click to view image in full size **Let’s get this files. We have a jpg file as well as a wordlist. I think we should extract the informations placed in the jpg file by steganography from the jpg file.** **Alright! Now we have a FTP username as well as a password.**

**Expected:** Section objective confirmed; continue to the next documented step.

### 5. FTP

Press enter or click to view image in full size **Of course wp-config.php file helped us.** **Okay, we found phpmyadmin username and password. Now we can access the database. Let’s go to phpmyadmin directory.**

**Expected:** Section objective confirmed; continue to the next documented step.

### 6. phpmyadmin

Press enter or click to view image in full size **Look at wp_users and wp_options tables (They are important tables).** ### wp_users **We found a hash. I cracked this hash with john and I found password. I logged in with this user and looked how to upload reverse shell there. But I can’t upload reverse shell there and i understood this user is a rabbit hole. Let’s look at wp_options table.** ### wp_options Press enter or click to view image in full size **There is a subdomain here.** Save it in /etc/hosts file with same IP address. **I checked up this subdomain and I understood that FTP service is bound the subdomain. Let’s upload a reverse shell to FTP and execute it with accessing the reve

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
