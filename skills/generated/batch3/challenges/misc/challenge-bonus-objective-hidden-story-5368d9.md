---
id: challenge-bonus-objective-hidden-story-5368d9
name: BONUS OBJECTIVE - Hidden Story
description: When we retrieve the strips of paper from the shredder in Objective 5 – Frosty Keypad we get a zip file with _“one thousand little tiny shredded pieces of paper—each scrap whispering a secret, waiting for the right hardware hacker to piece the puzzle back together!”_. We were able to piece these together for Objective 6.md), but that’s not the only hidden message they hold! Each jpg file in the zip file appears to hold an interesting string in the comments field of the metadata. I used a python script to extract comments field from metadata to a text file and then pasted the contents in cyberc
category: misc
triggers: [bonus objective - hidden story, encoding, sans holiday hack challenge 2024, bonus, objective, hidden, story]
tools: [python, strings, file, cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2024-d59114267e22
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# BONUS OBJECTIVE - Hidden Story

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2024-d59114267e22.json` (`TECH-EED6855A0008EA77`)
**Source validation:** `imported`

## When to use

- BONUS OBJECTIVE - Hidden Story
- encoding
- SANS Holiday Hack Challenge 2024

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ["==gN", "e s"]["==QO", "eal"]["=IjM", "y i"]["=ETM", "f t"]["=MTM", "Nor"]["=MjM", "f y"]["=kjM", "r),"]["=cTM", "not"]["=YTM", "e ("]["=gjM", "dee"]["==gM", "g a"]["=UjM", "re "]["==AO", "y r"]["==QN", " th"]["==AN", " in"]["=QTM", "th "]["==wM", "go,"]["=YjM", "a r"]["=ATM", "m o"]["=kTM", "o f"]

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: From_Base64('A-Za-z0-9+/=',true,false) Regular_expression('User defined','\\[([^\\]]+)\\]',false,false,false,false,false,false,'List capture groups') Find_/_Replace({'option':'Regex','string':', '},'%',true,false,true,false) Find_/_Replace({'option':'Simple string','string':'"'},'',true,false,true,false)

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: ==gN%e s ==QO%eal =IjM%y i =ETM%f t =MTM%Nor =MjM%f y =kjM%r), =cTM%not =YTM%e (

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: Remove_whitespace(false,true,true,true,true,false)

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
