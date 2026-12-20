---
id: challenge-st-code-i-6d9c4c
name: ST Code (I)
description: 198 solves / 50 points Author: ozetta Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: misc
triggers: [st code i, general, hkcert ctf 2023, code]
tools: [wget, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-c12617fc7a01
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# ST Code (I)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-c12617fc7a01.json` (`TECH-8C22F60FF7CD1E04`)
**Source validation:** `imported`

## When to use

- ST Code (I)
- general
- HKCERT CTF 2023

## Steps

### 1. Find the Flag

In this challenge, we can go the web application at http://stcode-3983gi.hkcert23.pwnable.hk:28211: In here, we can see that there're 3 routes (endpoints): /flag, /flag2, and /source. Let's go to /flag first: In here, there's a QR code. However, it looks a bit odd? Like some of those squares are rounded. Let's view the source page and take a look at what is it: Oh! It's an SVG (Scalable Vector Graphics) image! Hmm?? Wait a minute, why there're some random rx attribute? According to mdn web docs,

```bash
┌[siunam♥Mercury]-(~/ctf/HKCERT-CTF-2023/misc/ST-Code-(I))-[2023.11.12|20:37:55(HKT)]
└> cat flag1.svg | grep "<rect rx=" | cut -d"=" -f2 | cut -d'"' -f2 | tr -d "\n" | perl -lpe '$_=pack"B*",$_'
<REDACTED_FLAG>
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/HKCERT-CTF-2023/misc/ST-Code-(I))-[2023.11.12|20:30:23(HKT)] └> wget http://stcode-3983gi.hkcert23.pwnable.hk:28211/flag1 -O flag1.svg [...] ... ┌[siunam♥Mercury]-(~/ctf/HKCERT-CTF-2023/misc/ST-Code-(I))-[2023.11.12|20:31:59(HKT)] └> cat flag1.svg | grep " [...] ... ┌[siunam♥Mercury]-(~/ctf/HKCERT-CTF-2023/misc/ST-Code-(I))-[2023.11.12|20:33:07(HKT)] └> cat flag1.svg | grep " cat flag1.svg | grep "<rect rx=" | cut -d"=" -f2 "0" x "1" x "1" x "0" x [...] ... ┌[siunam♥Merc

## Placeholders to review

`HKCERT`, `HKT`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
