---
id: challenge-objective-15-hashcat-21aee4
name: OBJECTIVE 15 - Hashcat
description: _Completed by 18.42% of challenge participants_
category: misc
triggers: [objective 15 - hashcat, general, sans holiday hack challenge 2023, objective, hashcat]
tools: [file, hashcat]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2023-cc447b1ef6bc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 15 - Hashcat

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2023-cc447b1ef6bc.json` (`TECH-E3F6CFBDAB3A71DA`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 15 - Hashcat
- general
- SANS Holiday Hack Challenge 2023

## Steps

### 1. PROCEDURE :

This is a pretty easy one – we are conveniently given a hash file (hash.txt) to crack and a password list (password_list.txt) to go with it and we are instructed to use Hashcat to crack the password. First thing to do is to determine the hash type. This is easily achieved by looking at the contents of the hash.txt file and observing the string at the start of the file: The file starts with $krb5asrep$23 which means that it is a Kerberos ASREP token (as hinted at in the opening introduction of th

**Expected:** ~$ cat hash.txt $krb5asrep$23$alabaster_snowball@XMAS.LOCAL:22865a2bceeaa73227ea4021879eda02$8f07417379e610e2dcb0621462fec3675bb5a850aba31837d541e50c622dc5faee60e48e019256e466d29b4d8c43cbf5bf7264b12c21737499cfcb73d95a903005a6ab6d9689ddd2772b908fc0d0aef43bb34db66af1dddb55b64937d3c7d7e93a91a7f303fef96e17d7f5479bae25c0183e74822ac652e92a56d0251bb5d975c2f2b63f4458526824f2c3dc1f1fcbacb2f6e52022ba6e6b401660b43b5070409cac0cc6223a2bf1b4b415574d7132f2607e12075f7cd2f8674c33e40d8ed55628f1c3eb08dbb8845b0f3ba

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
