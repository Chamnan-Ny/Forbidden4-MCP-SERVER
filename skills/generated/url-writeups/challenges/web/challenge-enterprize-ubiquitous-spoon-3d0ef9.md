---
id: challenge-enterprize-ubiquitous-spoon-3d0ef9
name: Enterprize | ubiquitous-spoon
description: > Source: https://alexey-martynov.gitbook.io/ubiquitous-spoon/tryhackme/hard/enterprize A full scheme to get user and root.
category: web
triggers: [enterprize ubiquitous-spoon, tryhackme, web, enterprize, ubiquitous-spoon]
tools: [curl]
artifacts: [.json, .so, .conf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-edd353f0ec88
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Enterprize | ubiquitous-spoon

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-edd353f0ec88.json` (`TECH-BDEBBE2F76761EFD`)
**Source validation:** `imported`

## When to use

- Enterprize | ubiquitous-spoon
- TryHackMe
- web

## Steps

### 1. Enumeration

### port scan ### http Scanning for directories: We have an access to file `composer.json`. Here we can see installed typo3 cms, but where is it? ### vhost brute-force And we have a location of typo3 cms. ### maintest.enterprize.thm dirs brute-force <http://maintest.enterprize.thm/typo3conf/> reveals interesting file `LocalConfiguration.old`.

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Gaining access

This file `LocalConfiguration.old` contains `encryptionKey` value which I think critical for the CMS. First link in google leads to this brilliant article: <https://www.synacktiv.com/en/publications/typo3-leak-to-remote-code-execution.html>. Dude exploits Typo3 with leaked encryptionKey and he obtains RCE via deserialization... In order to gain RCE we need for our payload to reach unserialize method which will trigger execution of gadget chain. To generate a gadget chain use `phpggc`. Simple backdoor: As author of the article, we use phpggc to gain gadget chain to write our backdoor in a specified file on a server: Also, create a custom script on php to generate HMAC with SHA1 as algorithm,

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. Privilege escalation

### john Exploring john's home directory found binary file `myapp` that loads `/usr/bin/libcustom.so`. Exfiltrate myapp and libcustom.so to your machine for further analysis. I analysed the binary and lib. myapp just loads do_ping function from library. That function puts Test... in stdout. PayloadsAllTheThings suggests further: <https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/Methodology%20and%20Resources/Linux%20-%20Privilege%20Escalation.md#shared-library>. With this in mind, we check /etc/ld.so.conf.d/ folder on configs from where to load libraries. Inside, we see: So, a file x86_64-libc.conf is actual symlink on file `/home/john/develop/test.conf` which john deleted, I t

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
