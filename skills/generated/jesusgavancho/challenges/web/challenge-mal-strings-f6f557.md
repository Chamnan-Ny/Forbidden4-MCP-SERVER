---
id: challenge-mal-strings-f6f557
name: MAL Strings
description: You are here amongst the Malware series: 3. MP: Strings ﻿What are "strings"?﻿ From a programming perspective, "strings" is the term given for data handled by an application. At a broader view, these pieces of data are used to store information such as text to numerical values. For example, let's say we have an application such as a calculator. A user will have to input two numerical values (e.g. 1 and 5) combined with an operator (e.g. + or plus) addition in this case. These values will be stored as "strings". However "strings" can be stored within the application itself - where no input is ne
category: web
triggers: [mal strings, general, unknown, mal, strings]
tools: [strings, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-d74c1a45d594
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# MAL Strings

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-d74c1a45d594.json` (`TECH-B9FE6DE7A916C9FD`)
**Source validation:** `imported`

## When to use

- MAL Strings
- general
- Unknown

## Steps

### 1. Practical: Extracting "strings" From an Application

Download the material attached to the task. It is a little console program I have written in c++ for this example that replicates a login prompt. We will be using Kali Linux. You can use the one provided by TryHackMe for this task or your own. As displayed above, if you were to execute this on Windows you'd be greeted with a prompt asking for a Username and password. The problem is, we don't know what the credentials are but we want to get in! Let's have a look into how the application understan Documented artifact: ┌──(kali㉿kali)-[~/Downloads/mal_strings] └─$ strings LoginForm.exe > loginform.txt ┌──(kali㉿kali)-[~/Downloads/mal_strings] └─$ ls LoginForm.exe loginform.txt ┌──(kali㉿kali)-[~/Downloads/mal_strings] └─$ mousepad loginform.txt

**Expected:** output to the terminal, perhaps we should save it to a file? You can "pipe" (or direct) the output to a file.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
