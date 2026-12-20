---
id: challenge-terms-and-conditions-stego-8bdc81
name: Terms and Conditions (stego)
description: There is a conspiracy theory called “Predictive Programming” that states that the Evil People in Charge (let’s call them “EPIC”) have made a deal with the Evil Boss (let’s call her “Lucy”) where they exchange their souls for power, fortune, and fame. However, the Good Boss (let’s call him “Josh”) doesn’t let the evil people just do whatever they want. Josh lets Lucy’s minions have some power, but they are required to warn their victims ahead of time of their nefarious plans. Of course, Lucy thinks that’s just stupid. If she did that, no one would fall for them! So to get around the rule, Lucy 
category: stego
triggers: [terms and conditions stego, general, 2023 deadface ctf, terms, conditions, stego]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-0f49cd14245b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Terms and Conditions (stego)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-0f49cd14245b.json` (`TECH-1885E5FB8C39D4C0`)
**Source validation:** `imported`

## When to use

- Terms and Conditions (stego)
- general
- 2023 Deadface CTF

## Steps

### 1. Solution

I watched the 10 minute video and took a screenshot of 16 symbols. It looks like it will be a QR code when put together. Use Gimp to piece the QR code back together. This takes you to files.lyttonlabs.org Looks like that is the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
