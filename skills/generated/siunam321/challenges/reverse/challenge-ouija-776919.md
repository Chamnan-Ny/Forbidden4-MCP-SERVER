---
id: challenge-ouija-776919
name: Ouija
description: You've made contact with a spirit from beyond the grave! Unfortunately, they speak in an ancient tongue of flags, so you can't understand a word. You've enlisted a medium who can translate it, but they like to take their time... Difficulty: Easy Overall difficulty for me: Very easy In this challenge, we can download a file: It's an ELF 64-bit LSB pie executable!
category: reverse
triggers: [ouija, general, unknown]
tools: [strings, file]
artifacts: [.zip, .so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-b633927cc483
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [dcode]
---
# Ouija

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-b633927cc483.json` (`TECH-1D58AB25BD97C650`)
**Source validation:** `imported`

## When to use

- Ouija
- general
- Unknown

## Steps

### 1. Background

You've made contact with a spirit from beyond the grave! Unfortunately, they speak in an ancient tongue of flags, so you can't understand a word. You've enlisted a medium who can translate it, but they like to take their time... Difficulty: Easy Overall difficulty for me: Very easy In this challenge, we can download a file: It's an ELF 64-bit LSB pie executable! Documented artifact: ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Ouija] └─# unzip rev_ouija.zip Archive: rev_ouija.zip creating: rev_ouija/ inflating: rev_ouija/ouija ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Ouija] └─# file rev_ouija/ouija rev_ouija/ouija: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=2cace162c306a34dcfc4837d648d047e2ea339fe, for GNU/Linux 3.2.0, not stripped

### 2. Find the flag

Let's use strings to list all the strings in the executable! Oh! That looks like a flag, and it's being rotated?? For the sake of simplicity, I'll use a caesar cipher decoder from dcode.fr: We found the flag!

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ouija/rev_ouija] └─# strings ouija [...] <REDACTED_FLAG> Retrieving key. done! Hmm, I don't like that one. Let's pick a new one. Yes, 18 will do nicely. Let's get ready to start. This might take a while! This one's a lowercase letter Wrapping it round... This one's an uppercase letter! We can leave this one alone. Okay, let's write down this letter! This is a pretty complex operation, you might want to check back later. You're still here? [...]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
