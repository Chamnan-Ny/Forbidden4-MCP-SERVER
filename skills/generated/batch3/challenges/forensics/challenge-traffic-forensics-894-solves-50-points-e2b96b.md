---
id: challenge-traffic-forensics-894-solves-50-points-e2b96b
name: Traffic (forensics, 894 solves, 50 points)
description: Unzip the traffic file and you have a bunch of zipped log files. Unzip the log files and grep for sketchy, which was hinted at in the description. You see sketchysite.github.io. Go to the site and get the flag.
category: forensics
triggers: [traffic forensics 894 solves 50 points, general, unknown, traffic, forensics, solves, points]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-8bbc93f22f84
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Traffic (forensics, 894 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-8bbc93f22f84.json` (`TECH-5BC5468F6F965332`)
**Source validation:** `imported`

## When to use

- Traffic (forensics, 894 solves, 50 points)
- general
- Unknown

## Steps

### 1. Solution

Unzip the traffic file and you have a bunch of zipped log files. Unzip the log files and grep for sketchy, which was hinted at in the description. You see sketchysite.github.io. Go to the site and get the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
