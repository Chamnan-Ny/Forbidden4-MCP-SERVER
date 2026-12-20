---
id: challenge-baby-s-first-heartbleed-3f1e81
name: Baby's First Heartbleed
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge difficulty: Easy
category: misc
triggers: [baby s first heartbleed, general, nahamcon eu ctf 2022, baby, first, heartbleed]
tools: [netcat, python, docker]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-ee139c318ef4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Baby's First Heartbleed

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-ee139c318ef4.json` (`TECH-F98A040E5496BC8E`)
**Source validation:** `imported`

## When to use

- Baby's First Heartbleed
- general
- NahamCon EU CTF 2022

## Steps

### 1. Find The Flag

Let's use nc(Netcat) to connect to the docker instance! Hmm... Let's type apple: The length of '5' is 1, we can use python3 to verify that: Wait what?? Umm... What if I typed the length more than 5? Let's try again: Hmm... Looks like the STRING ['apple'] is useless, and we can leak something interesting in LENGTH ['x']! How about we type 1337 in the length? Oh!! We leaked the flag! Flag: <REDACTED_FLAG> Documented artifact: ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/Baby's-First-Heartbleed] └─# nc challenge.nahamcon.com 31305 =============================================================================== _ _ _____ _ ____ _____ ____ _ _____ _____ ____ | | | | ____| / \ | _ \_ _| __ )| | | ____| ____| _ \ | |_| | _| / _ \ | |_) || | | _ \| | | _| | _| | | | | | _ | |___ / ___ \| _ < | | | |_) | |___| |___| |___| |_| | |_| |_|_____/_/ \_\_| \_\|_| |____/|_____|_____|_____|____/ =============================================================================== THANK YOU FOR CONNECTI

**Expected:** STRING ['apple']: apple LENGTH ['5']: ... ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/Baby's-First-Heartbleed] └─# python3 [...] >>> len('5') 1

### 2. Find The Flag (command 2)

Let's use nc(Netcat) to connect to the docker instance! Hmm... Let's type apple: The length of '5' is 1, we can use python3 to verify that: Wait what?? Umm... What if I typed the length more than 5? Let's try again: Hmm... Looks like the STRING ['apple'] is useless, and we can leak something interesting in LENGTH ['x']! How about we type 1337 in the length? Oh!! We leaked the flag! Flag: <REDACTED_FLAG> Documented artifact: LENGTH ['5']: 1 ... THE SERVER RETURNED: a TO VERIFY IF THE SERVER IS STILL THERE, PLEASE SUPPLY A STRING. STRING ['apple']:

**Expected:** STRING ['apple']: apple LENGTH ['5']: ... ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/Baby's-First-Heartbleed] └─# python3 [...] >>> len('5') 1

### 3. Find The Flag (command 3)

Let's use nc(Netcat) to connect to the docker instance! Hmm... Let's type apple: The length of '5' is 1, we can use python3 to verify that: Wait what?? Umm... What if I typed the length more than 5? Let's try again: Hmm... Looks like the STRING ['apple'] is useless, and we can leak something interesting in LENGTH ['x']! How about we type 1337 in the length? Oh!! We leaked the flag! Flag: <REDACTED_FLAG> Documented artifact: STRING ['apple']: apple LENGTH ['5']: 10 ... THE SERVER RETURNED: apple@appl

**Expected:** STRING ['apple']: apple LENGTH ['5']: ... ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/Baby's-First-Heartbleed] └─# python3 [...] >>> len('5') 1

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
