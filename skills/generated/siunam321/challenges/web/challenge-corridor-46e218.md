---
id: challenge-corridor-46e218
name: Corridor
description: Welcome to my another writeup! In this TryHackMe Corridor room, you'll learn: IDOR vulnerability, or Insecure Direct Object Reference! Without further ado, let's dive in.
category: web
triggers: [corridor, idor, tryhackme]
tools: [curl, python, john]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-efbbbe576e30
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Corridor

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-efbbbe576e30.json` (`TECH-0B127821B61A1615`)
**Source validation:** `imported`

## When to use

- Corridor
- idor
- TryHackMe

## Steps

### 1. Background

Can you escape the Corridor? Difficulty: Easy Overall difficulty for me: Very easy

**Expected:** You have found yourself in a strange corridor. Can you find your way back to where you came? In this challenge, you will explore potential IDOR vulnerabilities. Examine the URL endpoints you access as you navigate the website and note the hexadecimal values you find (they look an awful lot like a hash, don't they?). This could help you uncover website locations you were not expected to access.

### 2. HTTP on Port 80

First, let's add a domain to /etc/hosts: (Optional, but it's a good practice to do it.) In the home page, it seems like it's an empty page. But, if you look at the View-Source page (Ctrl + U): View-Source: Those hexadecimal values looks like a hash! (Hash has a fixed length.) Before we crack them, let's clean those up! Next, we can use hash-identifier to identify what is the hash algorithm: It's MD5 hash! Armed with this information, we can crack them via john, or John The Ripper: Hmm? It's all Documented artifact: ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor] └─# export RHOSTS={target_ip} ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor] └─# echo '$RHOSTS corridor.thm' | tee -a /etc/hosts

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor] └─# hash-identifier [...] HASH: {Redacted} Possible Hashs: [+] MD5 [+] Domain Cached Credentials - MD4(MD4(($pass)).(strtolower($username))) ... ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor] └─# john --wordlist=/usr/share/wordlists/rockyou.txt --format=RAW-MD5 cleaned_hash.txt [...] {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?

### 3. HTTP on Port 80 (command 2)

First, let's add a domain to /etc/hosts: (Optional, but it's a good practice to do it.) In the home page, it seems like it's an empty page. But, if you look at the View-Source page (Ctrl + U): View-Source: Those hexadecimal values looks like a hash! (Hash has a fixed length.) Before we crack them, let's clean those up! Next, we can use hash-identifier to identify what is the hash algorithm: It's MD5 hash! Armed with this information, we can crack them via john, or John The Ripper: Hmm? It's all Documented artifact: <area target="" alt="{Redacted}" title="{Redacted}" href="[{Redacted}](view-source:http://corri

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor] └─# hash-identifier [...] HASH: {Redacted} Possible Hashs: [+] MD5 [+] Domain Cached Credentials - MD4(MD4(($pass)).(strtolower($username))) ... ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor] └─# john --wordlist=/usr/share/wordlists/rockyou.txt --format=RAW-MD5 cleaned_hash.txt [...] {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?

### 4. HTTP on Port 80 (command 3)

First, let's add a domain to /etc/hosts: (Optional, but it's a good practice to do it.) In the home page, it seems like it's an empty page. But, if you look at the View-Source page (Ctrl + U): View-Source: Those hexadecimal values looks like a hash! (Hash has a fixed length.) Before we crack them, let's clean those up! Next, we can use hash-identifier to identify what is the hash algorithm: It's MD5 hash! Armed with this information, we can crack them via john, or John The Ripper: Hmm? It's all Documented artifact: ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor] └─# curl http://corridor.thm/ -o hash.txt ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor] └─# cat hash.txt | cut -d '"' -f 4 | awk 'length($0) == 32' > cleaned_hash.txt

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor] └─# hash-identifier [...] HASH: {Redacted} Possible Hashs: [+] MD5 [+] Domain Cached Credentials - MD4(MD4(($pass)).(strtolower($username))) ... ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor] └─# john --wordlist=/usr/share/wordlists/rockyou.txt --format=RAW-MD5 cleaned_hash.txt [...] {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?) {Redacted} (?

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
