---
id: challenge-bolt-8999bd
name: Bolt
description: found port 22, 80, 8000 password found in (source code) Content Management System (CMS). These web applications are used to manage content on a website. For example, blogs, news sites, e-commerce sites and more! * gobuster, feroxbuster nothing so search on Google like *bolt cms default login page* then Go to the login page at http:\//yourdomain.com/bolt Sign up with your: Username or email. login to IP:8000/bolt/login with Bolt:boltadmin123 and get version CMS *Bolt 3.7.1* bolt CMS 3.7.0
category: web
triggers: [bolt, general, unknown]
tools: [gobuster, feroxbuster]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-773281caf89f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Bolt

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-773281caf89f.json` (`TECH-2C5E6C87BF364E06`)
**Source validation:** `imported`

## When to use

- Bolt
- general
- Unknown

## Steps

### 1. Metasploit

use 0

**Expected:** msfconsole -q ... search bolt ... ==<REDACTED_FLAG>== - What port number has a web server with a CMS running? *8000* - What is the username we can find in the CMS? *Bolt* - What is the password we can find for the username? *boltadmin123* - What version of the CMS is installed on the server? (Ex: Name 1.1.1) *Bolt 3.7.1* - There's an exploit for a previous version of this CMS, which allows authenticated RCE. Find it on Exploit DB. What's its EDB-ID? *48296* - Metasploit recently added an exploit

### 2. Metasploit (command 2)

use 0

**Expected:** msfconsole -q ... search bolt ... ==<REDACTED_FLAG>== - What port number has a web server with a CMS running? *8000* - What is the username we can find in the CMS? *Bolt* - What is the password we can find for the username? *boltadmin123* - What version of the CMS is installed on the server? (Ex: Name 1.1.1) *Bolt 3.7.1* - There's an exploit for a previous version of this CMS, which allows authenticated RCE. Find it on Exploit DB. What's its EDB-ID? *48296* - Metasploit recently added an exploit

### 3. Metasploit (command 3)

use 0

**Expected:** msfconsole -q ... search bolt ... ==<REDACTED_FLAG>== - What port number has a web server with a CMS running? *8000* - What is the username we can find in the CMS? *Bolt* - What is the password we can find for the username? *boltadmin123* - What version of the CMS is installed on the server? (Ex: Name 1.1.1) *Bolt 3.7.1* - There's an exploit for a previous version of this CMS, which allows authenticated RCE. Find it on Exploit DB. What's its EDB-ID? *48296* - Metasploit recently added an exploit

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
