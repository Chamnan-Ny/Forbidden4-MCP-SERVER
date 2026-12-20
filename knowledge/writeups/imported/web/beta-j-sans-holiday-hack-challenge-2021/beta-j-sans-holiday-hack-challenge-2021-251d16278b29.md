# CHALLENGES

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA7C8462652EDB36`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2021
> Original path: CHALLENGES.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2021/blob/c4aa4494b21d750b8922b0385edba9eb388ec02b/CHALLENGES.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2021
**Difficulty:** 

## Description

HELP! That wily Jack Frost modified one of our naughty/nice records, and right before Christmas! Can you help us figure out which one? We’ve installed exiftool for your convenience!

## Concept

HELP! That wily Jack Frost modified one of our naughty/nice records, and right before Christmas! Can you help us figure out which one? We’ve installed exiftool for your convenience!

## Objective

HELP! That wily Jack Frost modified one of our naughty/nice records, and right before Christmas! Can you help us figure out which one? We’ve installed exiftool for your convenience!

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- LEVEL 8 – Two Paths, Your Choice:

## Tools

nmap, curl, netcat, strings, file, exiftool, ltrace, strace

## Phases

### analysis: PROCEDURE :

If I try to run the app I get an error message saying the app is failing on yara_rule_135. I can open yara rules to see that rule 135 is looking for a match to the string candycane. Opening the app with nano and changing the string candycane to candyc@ne allows me to bypass yara rule 135 but I am now being blocked by yara_rule_1056. To bypass this one I opened the binary as a hex file in vim using: I then found one of the hex strings defined in yara rule 1056 and modified it slightly (I only nee

**Expected:** $ xxd the_critical_elf_app | vi –

**Fallback:** If I try to run the app I get an error message saying the app is failing on yara_rule_135.

### analysis: LEVEL 8 – Two Paths, Your Choice:

back to top

```text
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

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2021`
- Path: `CHALLENGES.md`
- Commit: `c4aa4494b21d750b8922b0385edba9eb388ec02b`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2021/blob/c4aa4494b21d750b8922b0385edba9eb388ec02b/CHALLENGES.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
