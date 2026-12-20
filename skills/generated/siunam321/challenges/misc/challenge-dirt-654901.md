---
id: challenge-dirt-654901
name: Dirt
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge static score: 50
category: misc
triggers: [dirt, general, knightctf 2023]
tools: [strings, file]
artifacts: [.zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-aa9a6a3e0d28
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Dirt

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-aa9a6a3e0d28.json` (`TECH-28208684B982511B`)
**Source validation:** `imported`

## When to use

- Dirt
- general
- KnightCTF 2023

## Steps

### 1. Find the flag

In the challenge's description, we can download an attachment. Let's download it: It's a zip archive file. We can unzip that: Oh! Looks like we found the flag?? However, it looks like it's reversed. Let's use rev to reverse it back: Nice! We found the flag! Flag: <REDACTED_FLAG>

```bash
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Misc/Dirt)-[2023.01.21|13:42:50(HKT)]
└> file dirt.zip
dirt.zip: Zip archive data, at least v1.0 to extract, compression method=store
```

### 2. Find the flag (command 2)

In the challenge's description, we can download an attachment. Let's download it: It's a zip archive file. We can unzip that: Oh! Looks like we found the flag?? However, it looks like it's reversed. Let's use rev to reverse it back: Nice! We found the flag! Flag: <REDACTED_FLAG>

```bash
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Misc/Dirt)-[2023.01.21|13:42:52(HKT)]
└> unzip dirt.zip
Archive:  dirt.zip
   creating: challenge/
   creating: challenge/}/
   creating: challenge/}/s/
   creating: challenge/}/s/r/
   creating: challenge/}/s/r/3/
   creating: challenge/}/s/r/3/d/
   creating: challenge/}/s/r/3/d/l/
   creating: challenge/}/s/r/3/d/l/0/
   creating: challenge/}/s/r/3/d/l/0/f/
   creating: challenge/}/s/r/3/d/l/0/f/_/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/f/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/f/{/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/f/{/F/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/f/{/F/T/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/f/{/F/T/C/
   creating: challenge/}/s/r/3/d/l/0/f/_/3/d/1/5/n/1/_/s/r/3/d/l/0/f/{/F/T/C/K/
```

### 3. Find the flag (command 3)

In the challenge's description, we can download an attachment. Let's download it: It's a zip archive file. We can unzip that: Oh! Looks like we found the flag?? However, it looks like it's reversed. Let's use rev to reverse it back: Nice! We found the flag! Flag: <REDACTED_FLAG> Documented artifact: }sr3dl0f_3d15n1_sr3dl0f{FTCK

## Placeholders to review

`HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
