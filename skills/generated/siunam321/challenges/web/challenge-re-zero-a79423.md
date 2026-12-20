---
id: challenge-re-zero-a79423
name: Re:Zero
description: 210 solves / 150 points Author: GonJK Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [re zero, general, hkcert ctf 2023, zero]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-2c8436adaca2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Re:Zero

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-2c8436adaca2.json` (`TECH-0E426B365DC21F32`)
**Source validation:** `imported`

## When to use

- Re:Zero
- general
- HKCERT CTF 2023

## Steps

### 1. Enumeration

In this challenge, we can go to a web application: In here, we can play a multiplayer game called "BrowserQuest". BrowserQuest is a tribute to classic video-games with a multiplayer twist. You play as a young warrior driven by the thrill of adventure. No princess to save here, just a dangerous world filled with treasures to discover. And it’s all done in glorious HTML5 and JavaScript. (from https://hacks.mozilla.org/2012/03/browserquest/) Without further ado, let's dive into the game! After clic

**Expected:** {"hasAlreadyPlayed":true,"player":{"name":"siunam","weapon":"sword1","armor":"clotharmor","image":"data:image/png;base64,iVBORw0[...]ggg=="},"achievements":{"unlocked":[],"ratCount":0,"skeletonCount":0,"totalKills":0,"totalDmg":0,"totalRevives":0}} ... { "hasAlreadyPlayed": true, "player": { "name": "siunam", "weapon": "sword1", "armor": "clotharmor", "image": "data:image/png;base64,iVBORw0[...]ggg==" }, "achievements": { "unlocked": [], "ratCount": 0, "skeletonCount": 0, "totalKills": 0, "total

### 2. Exploitation

But before we do that, we need to know the format of the achievements. So let's try to talk to an NPC and get a sample: Then, view the local storage data key's value again: Now we know the format of the achievements! Let's modify that! Finally, copy and paste the above modified JSON data, and refresh the page: We got the flag! Flag: <REDACTED_FLAG> Documented artifact: { "hasAlreadyPlayed": true, "player": { "name": "siunam", "weapon": "sword1", "armor": "clotharmor", "image": "data:image/png;base64,iVBORw0[...]ggg==" }, "achievements": { "unlocked": [ 4 ], "ratCount": 0, "skeletonCount": 0, "totalKills": 0, "totalDmg": 0, "totalRevives": 0 } }

### 3. Exploitation (command 2)

But before we do that, we need to know the format of the achievements. So let's try to talk to an NPC and get a sample: Then, view the local storage data key's value again: Now we know the format of the achievements! Let's modify that! Finally, copy and paste the above modified JSON data, and refresh the page: We got the flag! Flag: <REDACTED_FLAG> Documented artifact: { "hasAlreadyPlayed": true, "player": { "name": "siunam", "weapon": "sword1", "armor": "clotharmor", "image": "data:image/png;base64,iVBORw0[...]ggg==" }, "achievements": { "unlocked": [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20 ], "ratCount": 0, "skeletonCount": 0, "totalKills": 0, "totalDmg": 0, "totalRevives": 0 } }

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
