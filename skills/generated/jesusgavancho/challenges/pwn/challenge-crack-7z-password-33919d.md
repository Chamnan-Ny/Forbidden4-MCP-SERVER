---
id: challenge-crack-7z-password-33919d
name: crack 7z password
description: First we need to convert the .7z file to hash. If we got the error “Can't locate Compress/Raw/Lzma.pm in @INC...”, we need to install libcompress-raw-lzma-perl package so try:
category: pwn
triggers: [crack 7z password, general, unknown, crack, password]
tools: [file, hashcat, john]
artifacts: [.7z, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-491c56a254c1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# crack 7z password

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-491c56a254c1.json` (`TECH-468C0D5E87EC0443`)
**Source validation:** `imported`

## When to use

- crack 7z password
- general
- Unknown

## Steps

### 1. 1. Convert to Hash

First we need to convert the .7z file to hash. If we got the error “Can't locate Compress/Raw/Lzma.pm in @INC...”, we need to install libcompress-raw-lzma-perl package so try:

```bash
7z2john example.7z > hash.txt
# or
/usr/share/john/7z2john.pl example.7z > hash.txt
```

### 2. 1. Convert to Hash (command 2)

First we need to convert the .7z file to hash. If we got the error “Can't locate Compress/Raw/Lzma.pm in @INC...”, we need to install libcompress-raw-lzma-perl package so try:

```bash
sudo apt install libcompress-raw-lzma-perl
```

### 3. 2. Crack the Hash

Now we can crack the hash with one of the commands below:

```bash
john --wordlist=wordlist.txt hash.txt
# or
hashcat -m 11600 hash.txt wordlist.txt
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
