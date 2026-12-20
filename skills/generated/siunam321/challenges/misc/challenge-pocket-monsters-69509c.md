---
id: challenge-pocket-monsters-69509c
name: pocket-monsters
description: Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆ Something happened to my save and now my game won't run :sadge: all my precious Pokemon are gone :sob: please help... Flag format: buckeye(...) Author: gsemaj Difficulty: Medium
category: misc
triggers: [pocket-monsters, encoding, buckeyectf 2022]
tools: [python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-a91928bd7994
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# pocket-monsters

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-a91928bd7994.json` (`TECH-B7ECC662BA4F2A54`)
**Source validation:** `imported`

## When to use

- pocket-monsters
- encoding
- BuckeyeCTF 2022

## Steps

### 1. Find the flag

In this challenge, we can download a file: After some googling, this .sav extension is a Pokemon save file! Let's transfer this file to my Windows 10 virutal machine! Now, we can download a tool that allow us to modify the save file via PKHeX: In here, we can see a box that fills with lots of Pokemons. Let's dump them! Then, we can view the PKM database: In here, we can also create a data report: Hmm... The all of the pokemon's nickname looks like the flag! Flag: buckeye(90774-3mu1473-3m-411) Documented artifact: ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/pocket-monsters] └─# python3 -m http.server 80 Serving HTTP on 0.0.0.0 port 80 (http://0.0.0.0:80/) ... PS C:\Users\Student\Desktop> Invoke-WebRequest -Uri http://{target_ip}/pocket-monsters.sav -OutFile .\pocket-monsters.sav

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/pocket-monsters] └─# file pocket-monsters.sav pocket-monsters.sav: data

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
