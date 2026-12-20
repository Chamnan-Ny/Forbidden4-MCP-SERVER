---
id: challenge-web-enumeration-1f85ce
name: Web Enumeration
description: Welcome to Web Enumeration! In this room, we'll be showcasing some of the most fundamental tools used in the enumeration stage of a web target. Good enumeration skills are vital in penetration testing -- how else are you supposed to know what you're targeting?! It is, however, rather easy to fall into rabbit holes. The tools we'll showcase will hopefully make this process easier. You'll be able to apply the knowledge gained for each tool on an Instance dedicated to each tool. Prerequisities for this lab You will need to be connected to the TryHackMe network if you are not using the TryHackMe A
category: web
triggers: [web enumeration, sql_injection, unknown, web, enumeration]
tools: [nmap, gobuster, dirb, nikto, curl, file, git]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-0707370f1cd5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web Enumeration

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-0707370f1cd5.json` (`TECH-4001F58985F62B3A`)
**Source validation:** `imported`

## When to use

- Web Enumeration
- sql_injection
- Unknown

## Steps

### 1. 1.3. Practical: Gobuster (Deploy #1)

Gobuster Challenges Now's your chance to check what you've learned. Deploy the VM, allow five minutes for it to fully deploy and answer the following questions! Good luck! You will also need to add "webenum.thm" to your /etc/hosts file to start off with like so: echo "{target_ip} webenum.thm" >> /etc/hosts You will also need to add any virtual hosts that you discover through the same way, before you can visit them in your browser i.e.: echo "{target_ip} mysubdomain.webenum.thm" >> /etc/hosts A Documented artifact: ┌──(root㉿kali)-[/home/kali] └─# echo "{target_ip} webenum.thm" >> /etc/hosts ┌──(root㉿kali)-[/home/kali] └─# echo "{target_ip} mysubdomain.webenum.thm" >> /etc/hosts ┌──(root㉿kali)-[/home/kali] └─# cat /etc/hosts 127.0.0.1 localhost {target_ip} kali {target_ip} magician {target_ip} git.git-and-crumpets.thm {target_ip} hipflasks.thm hipper.hipflasks.thm {target_ip} raz0rblack raz0rblack.thm {target_ip} lab.enterprise.thm {target_ip} source {target_ip} CONTROLLER.local {target_

**Expected:** ┌──(kali㉿kali)-[~] └─$ gobuster dir -u http://webenum.thm -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -t 64 =============================================================== Gobuster v3.1.0 by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart) =============================================================== [+] Url: http://webenum.thm [+] Method: GET [+] Threads: 64 [+] Wordlist: /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt [+] Negative Status codes: 404 

### 2. 1.3. Practical: Gobuster (Deploy #1) (command 2)

Gobuster Challenges Now's your chance to check what you've learned. Deploy the VM, allow five minutes for it to fully deploy and answer the following questions! Good luck! You will also need to add "webenum.thm" to your /etc/hosts file to start off with like so: echo "{target_ip} webenum.thm" >> /etc/hosts You will also need to add any virtual hosts that you discover through the same way, before you can visit them in your browser i.e.: echo "{target_ip} mysubdomain.webenum.thm" >> /etc/hosts A Documented artifact: ┌──(kali㉿kali)-[~] └─$ curl -s http://{target_ip}/VIDEO/flag.php <REDACTED_FLAG>

**Expected:** ┌──(kali㉿kali)-[~] └─$ gobuster dir -u http://webenum.thm -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -t 64 =============================================================== Gobuster v3.1.0 by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart) =============================================================== [+] Url: http://webenum.thm [+] Method: GET [+] Threads: 64 [+] Wordlist: /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt [+] Negative Status codes: 404 

### 3. 2.2. Practical: WPScan (Deploy #2)

Deploy the Instance attached to this task. You will need to add the {target_ip} and domain wpscan.thm to your /etc/hosts file like below: Replacing "DEPLOYED_INSTANCE_IP_HERE" with {target_ip} and waiting 5 minutes for the Instance to setup before scanning. Enumerate the site, what is the name of the theme that is detected as running? twentynineteen* WPScan says that this theme is out of date, what does it suggest is the number of the latest version? You may need to update your WPScan version.

**Expected:** ┌──(root㉿kali)-[/home/kali] └─# echo '{target_ip} wpscan.thm' >> /etc/hosts ┌──(kali㉿kali)-[~] └─$ wpscan --url http://wpscan.thm --enumerate t _______________________________________________________________ __ _______ _____ \ \ / / __ \ / ____| \ \ /\ / /| |__) | (___ ___ __ _ _ __ ® \ \/ \/ / | ___/ \___ \ / __|/ _` | '_ \ \ /\ / | | ____) | (__| (_| | | | | \/ \/ |_| |_____/ \___|\__,_|_| |_| WordPress Security Scanner by the WPScan Team Version 3.8.22 Sponsored by Automattic - https://automa

### 4. 3.2. Nikto Practical (Deploy #3)

Deploy the Instance attached to this task. Allow five minutes for it to fully deploy before you begin your Nikto scans! Use Nikto to assess the ports on MACHINE_IP to answer the following questions: What is the name & version of the web server that Nikto has determined running on port 80? Provide the full answer from the output Apache/2.4.7* There is another web server running on another port. What is the name & version of this web server? Ensure you have waited 5 minutes for the Instance to ful Documented artifact: ──(kali㉿kali)-[~] └─$ nikto -h {target_ip} -p 80 - Nikto v2.1.6 --------------------------------------------------------------------------- + Target IP: {target_ip} + Target Hostname: {target_ip} + Target Port: 80 + Start Time: 2022-10-03 19:46:32 (GMT-4) --------------------------------------------------------------------------- + Server: Apache/2.4.7 (Ubuntu) + The anti-clickjacking X-Frame-Options header is not present. + The X-XSS-Protection header is not defined. This 

**Expected:** output Apache/2.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
