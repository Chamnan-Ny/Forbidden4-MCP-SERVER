---
id: challenge-adventure-time-k4p-s-write-ups-65aa17
name: Adventure Time | k4p's Write-ups
description: > Source: https://k4p-0.github.io/posts/Adventure-Time/ Adventure Time Adventure Time [Adventure Time Room](https://tryhackme.com/r/room/adventuretime)
category: web
triggers: [adventure time k4p s write-ups, web, adventure, time, k4p, write-ups]
tools: [curl]
artifacts: [.jpg, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-fea083ff1e94
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Adventure Time | k4p's Write-ups

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-fea083ff1e94.json` (`TECH-DEB3C6B1B6085DD6`)
**Source validation:** `imported`

## When to use

- Adventure Time | k4p's Write-ups
- web

## Steps

### 1. Enumeration __

Nmap Scan: __ ` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 | ┌──(kali㉿kali)-[~/Adventure] └─$ sudo nmap -sS -p- -T4 10.10.70.125 -oN TCP.nmap [sudo] password for kali: Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-11-14 13:20 EST Nmap scan report for 10.10.70.125 Host is up (0.095s latency). Not shown: 65530 closed tcp ports (reset) PORT STATE SERVICE 21/tcp open ftp 22/tcp open ssh 80/tcp open http 443/tcp open https 31337/tcp open Elite Nmap done: 1 IP address (1 host up) scanned in 914.61 seconds ---|--- `

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Flag 1 __

Looking through the webpages we find this page on`https://ip_address/` [](/assets/img/CTFs/Adventure_Time/https_page_1.jpg) Using a Gobuster scan we find another directory called `/candybar/` [](/assets/img/CTFs/Adventure_Time/gobuster_1.jpg) This leads us to a webpage that has a clue [](/assets/img/CTFs/Adventure_Time/https_page_2.jpg) Using [CyberChef](https://cyberchef.org/) and [dCode](https://www.dcode.fr/en) we are able to decrypt this clue using base32 and a ROT cipher [](/assets/img/CTFs/Adventure_Time/cyberchef_1.jpg) [](/assets/img/CTFs/Adventure_Time/dcode_1.jpg) Checking the SSL Certificate gives us a domain name to use [](/assets/img/CTFs/Adventure_Time/ssl_cert.jpg) Editing the

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. Flag 2 __

In the apple-guards’ home directory we find the`mbox` file that contains a message from marceline, that states they hid a file that will help improve our access [](/assets/img/CTFs/Adventure_Time/mbox_1.jpg) We can find that file by searching the filesystem for files that are owned by the user marceline [](/assets/img/CTFs/Adventure_Time/find_1.jpg) Running the file `helper` we are greeted with another clue, and we are given the encrypted text `Gpnhkse` along with a key `gone` [](/assets/img/CTFs/Adventure_Time/helper_1.jpg) Using a Vigenere Cipher we are able to decrypt the text [](/assets/img/CTFs/Adventure_Time/vigenere_1.jpg) Using the answer, we are given the password to marceline’s acc

**Expected:** Section objective confirmed; continue to the next documented step.

### 4. Flag 3 __

In marceline’s home directory the file`I-got-a-secret.txt` contains another clue [](/assets/img/CTFs/Adventure_Time/secret.jpg) The binary code can be decrypted using a spoon interpreter [](/assets/img/CTFs/Adventure_Time/spoon.jpg) Using the new magic word `ApplePie` at port `31337` gives us the password for peppermint-butler [](/assets/img/CTFs/Adventure_Time/telnet_2.jpg) Switching to the peppermint-butler account, you can find the flag in their home directory [](/assets/img/CTFs/Adventure_Time/flag_3.jpg)

**Expected:** Section objective confirmed; continue to the next documented step.

### 5. Flag 4 __

In peppermint-butler’s home directory we can find a file called`butler-1.jpg`, we can copy that so we can take a closer look at it [](/assets/img/CTFs/Adventure_Time/scp.jpg) However, upon initial inspection nothing immediately stands out about the image [](/assets/img/CTFs/Adventure_Time/butler.jpg) Continuing our enumeration, we find two interesting files when we search the filesystem for files owned by the user peppermint-butler [](/assets/img/CTFs/Adventure_Time/find_2.jpg) [](/assets/img/CTFs/Adventure_Time/find_3.jpg) These contain passwords that will allow us to find hidden information inside `butler-1.jpg` [](/assets/img/CTFs/Adventure_Time/steg.jpg) [](/assets/img/CTFs/Adventure_Tim

**Expected:** Section objective confirmed; continue to the next documented step.

### 6. Flag 5 __

While we are enumerating the machine, the`exim4` binary stands out when we are checking for SUID vulnerabilities [](/assets/img/CTFs/Adventure_Time/suid.jpg) Upon further investigation this version of exim4 seems to be exploitable [](/assets/img/CTFs/Adventure_Time/dpkg.jpg) [](/assets/img/CTFs/Adventure_Time/searchsploit_1.jpg) After finding our exploit the next step is to get the exploit onto the target machine [](/assets/img/CTFs/Adventure_Time/searchsploit_2.jpg) [](/assets/img/CTFs/Adventure_Time/python_server.jpg) [](/assets/img/CTFs/Adventure_Time/wget.jpg) To get the exploit to work we need to make sure that we are connecting to the correct port, we can check the port the service is

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
