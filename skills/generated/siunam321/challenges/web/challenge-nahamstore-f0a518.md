---
id: challenge-nahamstore-f0a518
name: NahamStore
description: 1. Jimmy Jones SSN: Note: To finish this question, you have to complete Task 9 - RCE question 2 first. Rustscan: We can use ffuf to fuzz tthe subdomain: Found subdomains: www, shop, marketing, stock Let's append those subdomains to /etc/hosts: www.nahamstore.thm and shop.nahamstore.thm redirects me to nahamstore.thm. stock.nahamstore.thm is a API endpoint: marketing.nahamstore.thm is a "Marketing Manager Campaigns": Enumerating hidden directories:* nahamstore.thm: robots.txt: Nothing in robots.txt After finishing Task 9 - RCE question 2... In the nahamstore-2020-dev subdomain, we can see it's 
category: web
triggers: [nahamstore, sql_injection, tryhackme]
tools: [gobuster, ffuf, feroxbuster, dirb, burpsuite, sqlmap, curl, netcat, python, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-89ada5819f3d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# NahamStore

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-89ada5819f3d.json` (`TECH-72C48A02F29CA940`)
**Source validation:** `imported`

## When to use

- NahamStore
- sql_injection
- TryHackMe

## Steps

### 1. Background

In this room you will learn the basics of bug bounty hunting and web application hacking Difficulty: Medium Overall difficulty for me: Hard Add nahamstore.thm domain to /etc/hosts: Documented artifact: To start the challenge you'll need to add an entry into your /etc/hosts or c:\windows\system32\drivers\etc\hosts file pointing to your deployed TryHackMe box. For Example: {target_ip} nahamstore.thm When enumerating subdomains you should perform it against the nahamstore.com domain. When you find a subdomain you'll need to add an entry into your /etc/hosts or c:\windows\system32\drivers\etc\hosts file pointing towards your deployed TryHackMe box IP address and substitute .com for .thm . For example if you discover the subdomain whatever.nahamstore.com you would add the following entry: {target_ip} something.nahamstore.thm You'll now be able to view http://something.nahamstore.thm in your browser. The tasks can be performed in any order but we suggest starting with subdomain enumeration.

**Expected:** NahamStore has been created to test what you've learnt with NahamSec's "Intro to Bug Bounty Hunting and Web Application Hacking" Udemy Course. Deploy the machine and once you've got an IP address move onto the next step! Udemy Course created by @NahamSec | Labs created By @adamtlangley

### 2. Background (command 2)

In this room you will learn the basics of bug bounty hunting and web application hacking Difficulty: Medium Overall difficulty for me: Hard Add nahamstore.thm domain to /etc/hosts: Documented artifact: ┌──(root🌸siunam)-[~/ctf/thm/ctf] └─# export RHOSTS={target_ip} ┌──(root🌸siunam)-[~/ctf/thm/ctf] └─# echo "$RHOSTS nahamstore.thm" | tee -a /etc/host

**Expected:** NahamStore has been created to test what you've learnt with NahamSec's "Intro to Bug Bounty Hunting and Web Application Hacking" Udemy Course. Deploy the machine and once you've got an IP address move onto the next step! Udemy Course created by @NahamSec | Labs created By @adamtlangley

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
