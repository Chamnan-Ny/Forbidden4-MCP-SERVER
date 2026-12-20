---
id: challenge-beginner-menu-408-solves-40-points-93167c
name: Beginner Menu, 408 solves, 40 points)
description: For this challenge we get the source and binary of a small application.
category: misc
triggers: [beginner menu 408 solves 40 points, general, 2023 buckeye ctf, beginner, menu, solves, points]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-9c2e499535ef
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Beginner Menu, 408 solves, 40 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-9c2e499535ef.json` (`TECH-FF6EB6044265FC60`)
**Source validation:** `imported`

## When to use

- Beginner Menu, 408 solves, 40 points)
- general
- 2023 Buckeye CTF

## Steps

### 1. Introduction

For this challenge we get the source and binary of a small application. Documented artifact: fgets(buf, 50, stdin); if(strcmp(buf, "0\n")==0){ printf("That's not an option\n"); exit(0); } if(atoi(buf) ==1){ printf(joke[(rand()%5)]); exit(0); } else if(atoi(buf) == 2){ printf(weather[(rand()%5)]); exit(0); } else if(atoi(buf) ==3){ while(num!=atoi(guess)){ printf("Guess the number I'm thinking of: "); fgets(guess, 50, stdin); if(atoi(guess)num){ printf("Guess lower!\n"); } } exit(0); } else if(atoi(buf)==4){ exit(0); } else if(atoi(buf)>4){ printf("That's not an option\n"); exit(0); } print_flag();

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
