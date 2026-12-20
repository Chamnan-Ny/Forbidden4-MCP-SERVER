---
id: challenge-i-wont-let-you-down-misc-1414-solves-50-points-6b9f0d
name: I Wont Let You Down (misc, 1414 solves, 50 points)
description: Go to the linked website and it's a rick roll. Use nmap on the ip address to get the open ports. Tried to ssh into the site but got a warning that shh is off limits. Used netcat to access the site nc {target_ip} 8888. Get rick rolled again but with the flag at the end.
category: misc
triggers: [i wont let you down misc 1414 solves 50 points, general, 2023 huntress ct, wont, let, down, misc, solves, points]
tools: [nmap, netcat]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-79074996bf02
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# I Wont Let You Down (misc, 1414 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-79074996bf02.json` (`TECH-3E032556E80CC35D`)
**Source validation:** `imported`

## When to use

- I Wont Let You Down (misc, 1414 solves, 50 points)
- general
- 2023 Huntress Ct

## Steps

### 1. Solution

Go to the linked website and it's a rick roll. Use nmap on the ip address to get the open ports. Tried to ssh into the site but got a warning that shh is off limits. Used netcat to access the site nc {target_ip} 8888. Get rick rolled again but with the flag at the end.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
