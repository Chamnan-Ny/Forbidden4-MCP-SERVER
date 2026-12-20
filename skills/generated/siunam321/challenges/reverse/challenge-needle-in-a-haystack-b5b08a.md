---
id: challenge-needle-in-a-haystack-b5b08a
name: Needle in a Haystack
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: reverse
triggers: [needle in a haystack, general, cyber apocalypse 2023, needle, haystack]
tools: [strings, file]
artifacts: [.zip, .so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-084799eeed5f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Needle in a Haystack

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-084799eeed5f.json` (`TECH-CBD60056759E07E2`)
**Source validation:** `imported`

## When to use

- Needle in a Haystack
- general
- Cyber Apocalypse 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: The haystack file is a 64-bit ELF executable, and it's not stripped. Let's try to run that! Hmm... Looks like it's fetching some string from the executable?? If so, we can use strings to list out all the strings in that executable: We found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack)-[2023.03.19|13:57:54(HKT)]
└> file rev_needle_haystack.zip
rev_needle_haystack.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack)-[2023.03.19|13:57:56(HKT)]
└> unzip rev_needle_haystack.zip
Archive:  rev_needle_haystack.zip
   creating: rev_needle_haystack/
  inflating: rev_needle_haystack/haystack
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/rev_needle_haystack)-[2023.03.19|13:58:13(HKT)] └> strings haystack [...] cyunkro kroucaloc, <REDACTED_FLAG> [...]

### 2. Find the flag (command 2)

In this challenge, we can download a file: The haystack file is a 64-bit ELF executable, and it's not stripped. Let's try to run that! Hmm... Looks like it's fetching some string from the executable?? If so, we can use strings to list out all the strings in that executable: We found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/rev_needle_haystack)-[2023.03.19|13:58:17(HKT)]
└> file haystack
haystack: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=4c6530f229889e6e1a1fe1e2f57add742ef51fd8, for GNU/Linux 3.2.0, not stripped
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/rev_needle_haystack)-[2023.03.19|13:58:13(HKT)] └> strings haystack [...] cyunkro kroucaloc, <REDACTED_FLAG> [...]

### 3. Find the flag (command 3)

In this challenge, we can download a file: The haystack file is a 64-bit ELF executable, and it's not stripped. Let's try to run that! Hmm... Looks like it's fetching some string from the executable?? If so, we can use strings to list out all the strings in that executable: We found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/rev_needle_haystack)-[2023.03.19|13:58:07(HKT)]
└> ./haystack
Hit enter to select a recording:
..."vayurjol"
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/rev_needle_haystack)-[2023.03.19|13:58:13(HKT)] └> strings haystack [...] cyunkro kroucaloc, <REDACTED_FLAG> [...]

## Placeholders to review

`HKT`, `LSB`, `SYSV`, `GNU`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
