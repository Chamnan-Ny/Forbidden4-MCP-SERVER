---
id: challenge-string-cheese-691b45
name: string-cheese
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ 644 solves / 112 points
category: reverse
triggers: [string-cheese, dynamic_analysis, la ctf 2023]
tools: [netcat, strings, file, ltrace]
artifacts: [.so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-88db20bccea7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# string-cheese

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-88db20bccea7.json` (`TECH-51CB4ECF651CA40C`)
**Source validation:** `imported`

## When to use

- string-cheese
- dynamic_analysis
- LA CTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a 64-bit ELF executable, and it's not stripped. Let's try to run it: So, we need to provide the correct favorite flavor of string cheese. Now, let's use strings to list out all the strings inside that binary: Found it! Favorite flavor of string cheese: blueberry Or, you can use ltrace to display calls that are made to shared libraries: Finally, nc to the challenge port, and read the flag: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:36:34(HKT)]
└> file string_cheese
string_cheese: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=85f5294fa950449028c1ef7655304e4e873172d2, for GNU/Linux 3.2.0, not stripped
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:36:35(HKT)]
└> chmod +x string_cheese
```

**Expected:** ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:38:22(HKT)] └> strings string_cheese [...] flag.txt Cannot read flag.txt. What's my favorite flavor of string cheese? blueberry ...how did you know? That isn't even a real flavor... Well I guess I should give you the flag now... Hmm... I don't think that's quite it. Better luck next time! [...]

### 2. Find the flag (command 2)

In this challenge, we can download a file: It's a 64-bit ELF executable, and it's not stripped. Let's try to run it: So, we need to provide the correct favorite flavor of string cheese. Now, let's use strings to list out all the strings inside that binary: Found it! Favorite flavor of string cheese: blueberry Or, you can use ltrace to display calls that are made to shared libraries: Finally, nc to the challenge port, and read the flag: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:36:37(HKT)]
└> ./string_cheese
What's my favorite flavor of string cheese? idk
Hmm... I don't think that's quite it. Better luck next time!
```

**Expected:** ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:38:22(HKT)] └> strings string_cheese [...] flag.txt Cannot read flag.txt. What's my favorite flavor of string cheese? blueberry ...how did you know? That isn't even a real flavor... Well I guess I should give you the flag now... Hmm... I don't think that's quite it. Better luck next time! [...]

### 3. Find the flag (command 3)

In this challenge, we can download a file: It's a 64-bit ELF executable, and it's not stripped. Let's try to run it: So, we need to provide the correct favorite flavor of string cheese. Now, let's use strings to list out all the strings inside that binary: Found it! Favorite flavor of string cheese: blueberry Or, you can use ltrace to display calls that are made to shared libraries: Finally, nc to the challenge port, and read the flag: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:38:23(HKT)]
└> ltrace ./string_cheese
printf("What's my favorite flavor of str"...)                    = 44
fflush(0x7f4fcbc7b760What's my favorite flavor of string cheese? )                                           = 0
fgets(test
"test\n", 256, 0x7f4fcbc7aa80)                             = 0x7ffc4d00c500
strcspn("test\n", "\n")                                          = 4
strcmp("test", "blueberry")                                      = 18
puts("Hmm... I don't think that's quit"...Hmm... I don't think that's quite it. Better luck next time!
)                      = 61
+++ exited (status 0) +++
```

**Expected:** ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:38:22(HKT)] └> strings string_cheese [...] flag.txt Cannot read flag.txt. What's my favorite flavor of string cheese? blueberry ...how did you know? That isn't even a real flavor... Well I guess I should give you the flag now... Hmm... I don't think that's quite it. Better luck next time! [...]

## Placeholders to review

`HKT`, `LSB`, `SYSV`, `GNU`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
