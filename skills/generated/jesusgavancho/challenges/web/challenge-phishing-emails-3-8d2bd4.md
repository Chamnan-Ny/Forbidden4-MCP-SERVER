---
id: challenge-phishing-emails-3-8d2bd4
name: Phishing Emails 3
description: Remember from Phishing Room 1; we covered how to manually sift through the email raw source code to extract information. In this room, we will look at various tools that will aid us in analyzing phishing emails. We will: Look at tools that will aid us in examining email header information. Cover techniques to obtain hyperlinks in emails, expand the URLs if they're URL shortened. Look into tools to give us information about potentially malicious links without directly interacting with a malicious link. Cover techniques to obtain malicious attachments from phishing emails and use malware sandbox
category: web
triggers: [phishing emails 3, general, unknown, phishing, emails]
tools: [nmap, netcat, strings, file, cyberchef]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-4b2b13099a87
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Phishing Emails 3

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-4b2b13099a87.json` (`TECH-A6980F67262BC2E0`)
**Source validation:** `imported`

## When to use

- Phishing Emails 3
- general
- Unknown

## Steps

### 1. Email body analysis

Now it's time to direct your focus to the email body. This is where the malicious payload may be delivered to the recipient either as a link or an attachment. Links can be extracted manually, either directly from an HTML formatted email or by sifting through the raw email header. Below is an example of obtaining a link manually from an email by right-clicking the link and choosing Copy Link Location. The same can be accomplished with the assistance of a tool. One tool that can aid us with this t Documented artifact: Obtain the file's SHA256 hash user@machine$ sha256sum Double\ Jackpot\ Slots\ Las\ Vegas.dot c650f397a9193db6a2e1a273577d8d84c5668d03c06ba99b17e4f6617af4ee83 Double Jackpot Slots Las Vegas.dot

### 2. Phishing Case 1

Scenario: You are a Level 1 SOC Analyst. Several suspicious emails have been forwarded to you from other coworkers. You must obtain details from each email for your team to implement the appropriate rules to prevent colleagues from receiving additional spam/phishing emails. Task: Use the tools discussed throughout this room (or use your own resources) to help you analyze each email header and email body. What brand was this email tailored to impersonate? netflix* What is the From email address?

**Expected:** ┌──(kali㉿kali)-[~] └─$ mkdir phishing_examples ┌──(kali㉿kali)-[~] └─$ cd phishing_examples ┌──(kali㉿kali)-[~/phishing_examples] └─$ ls ┌──(kali㉿kali)-[~/phishing_examples] └─$ pwd /home/kali/phishing_examples ┌──(kali㉿kali)-[~/phishing_examples] └─$ nc -nvlp 4444 > Phish3Case1.eml Ncat: Version 7.92 ( https://nmap.org/ncat ) Ncat: Listening on :::4444 Ncat: Listening on 0.0.0.0:4444 Ncat: Connection from {target_ip}. Ncat: Connection from {target_ip}:37680. ^C

### 3. Phishing Case 2

Scenario: You are a Level 1 SOC Analyst. Several suspicious emails have been forwarded to you from other coworkers. You must obtain details from each email for your team to implement the appropriate rules to prevent colleagues from receiving additional spam/phishing emails. A malicious attachment from a phishing email inspected in the previous Phishing Room was uploaded to Any Run for analysis. Task: Investigate the analysis and answer the questions below. Link: https://app.any.run/tasks/8bfd4c5 Documented artifact: press text report https://any.run/report/cc6f1a04b10bcb168aeec8d870b97bd7c20fc161e8310b5bce1af8ed420e2c24/8bfd4c58-ec0d-4371-bfeb-52a334b69f59?_gl=1*1g6zzin*_ga*NjgzNjk4ODY4LjE2NTk0NjQ5NTI.*_ga_53KB74YDZR*MTY2NTc3Mjg3My42LjAuMTY2NTc3Mjg4Ni40Ny4wLjA.&_ga=2.205946577.357482081.1665772874-683698868.1659464952 and this is the link to get sha256 and more info

### 4. Phishing Case 3

Scenario: You are a Level 1 SOC Analyst. Several suspicious emails have been forwarded to you from other coworkers. You must obtain details from each email for your team to implement the appropriate rules to prevent colleagues from receiving additional spam/phishing emails. A malicious attachment from a phishing email inspected in the previous Phishing Room was uploaded to Any Run for analysis. Task: Investigate the analysis and answer the questions below. Link: https://app.any.run/tasks/82d8adc Documented artifact: text report https://any.run/report/5f94a66e0ce78d17afc2dd27fc17b44b3ffc13ac5f42d3ad6a5dcfb36715f3eb/82d8adc9-38a0-4f0e-a160-48a5e09a6e83?_gl=1*7iitki*_ga*NjgzNjk4ODY4LjE2NTk0NjQ5NTI.*_ga_53KB74YDZR*MTY2NTc3Mjg3My42LjEuMTY2NTc3NDA5Ni4zNi4wLjA.&_ga=2.166689148.357482081.1665772874-683698868.1659464952 MALICIOUS Equation Editor starts application (CVE-2017-11882) EQNEDT32.EXE (PID: 1068)

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
