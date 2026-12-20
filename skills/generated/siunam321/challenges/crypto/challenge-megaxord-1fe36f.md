---
id: challenge-megaxord-1fe36f
name: megaxord
description: Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆ Some pesky wizard stole the article I was writing. I got it back, but it's all messed up now :( Hint: the wizard used the same magic on every character... Author: gsemaj Difficulty: Beginner
category: crypto
triggers: [megaxord, xor, buckeyectf 2022]
tools: [file, cyberchef]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-06bfe3f1398f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# megaxord

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-06bfe3f1398f.json` (`TECH-AAC8596AA3240D10`)
**Source validation:** `imported`

## When to use

- megaxord
- xor
- BuckeyeCTF 2022

## Steps

### 1. Find the flag

In this challenge, we can download a file: Hmm... As the challenge name suggested, this txt file has been XOR'ed! Now, we can upload this file to CyberChef to brute force to XOR keys: Looks like key 58 is the XOR key! Let's use that key to reverse back to plaintext! Found it! Flag: Documented artifact: ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Crypto/megaxord] └─# cat megaxord.txt 7/=*x 96?=*+x1+x96x5=*1;96x=6,=*,9165=6,x96*96;01+=x:-14,x9*7-6*96;01+=x -(=*x =6,91v*71*+,x:!x 9:96x6,=*,9165=6,tx+=;76x1,+x>77,9?=x>*75x,0=x -(=*x =6,91x,=4=.1+176x+=*1=+tx(*71*+,7/=*x

### 2. Find the flag (command 2)

In this challenge, we can download a file: Hmm... As the challenge name suggested, this txt file has been XOR'ed! Now, we can upload this file to CyberChef to brute force to XOR keys: Looks like key 58 is the XOR key! Let's use that key to reverse back to plaintext! Found it! Flag: Documented artifact: <REDACTED_FLAG>

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
