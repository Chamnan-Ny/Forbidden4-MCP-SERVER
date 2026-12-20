---
id: challenge-challenges-d72eb6
name: CHALLENGES
description: HELP! That wily Jack Frost modified one of our naughty/nice records, and right before Christmas! Can you help us figure out which one? We’ve installed exiftool for your convenience!
category: web
triggers: [challenges, general, sans holiday hack challenge 2021]
tools: [nmap, curl, netcat, strings, file, exiftool, ltrace, strace]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2021-251d16278b29
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CHALLENGES

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2021-251d16278b29.json` (`TECH-AA7C8462652EDB36`)
**Source validation:** `imported`

## When to use

- CHALLENGES
- general
- SANS Holiday Hack Challenge 2021

## Steps

### 1. PROCEDURE :

If I try to run the app I get an error message saying the app is failing on yara_rule_135. I can open yara rules to see that rule 135 is looking for a match to the string candycane. Opening the app with nano and changing the string candycane to candyc@ne allows me to bypass yara rule 135 but I am now being blocked by yara_rule_1056. To bypass this one I opened the binary as a hex file in vim using: I then found one of the hex strings defined in yara rule 1056 and modified it slightly (I only nee

**Expected:** $ xxd the_critical_elf_app | vi –

### 2. LEVEL 8 – Two Paths, Your Choice:

back to top

```bash
import elf, munchkins, levers, lollipops, yeeters, pits
all_lollipops = lollipops.get()
lever0 = levers.get(0)
for lollipop in all_lollipops:
    elf.moveTo(lollipop.position)  	# move from one lollipop to the next
elf.moveTo(lever0.position)  	# go to the lever
ans = lever0.data()   		# get the array from the lever
ans.insert(0,"munchkins rule")	# insert a string at index 0 of the array
lever0.pull(ans)  			# return the array as the answer
elf.moveDown(5)  			# move to the exit
elf.moveLeft(6)
elf.moveUp(5)
				#That’s 12 lines of code exactly!
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
