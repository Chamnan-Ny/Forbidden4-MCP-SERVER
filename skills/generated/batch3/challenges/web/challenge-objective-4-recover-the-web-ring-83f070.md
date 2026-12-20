---
id: challenge-objective-4-recover-the-web-ring-83f070
name: OBJECTIVE 4 - Recover the Web Ring (276b69)
description: Open the door to the Boria Mines. Help Alabaster Snowball in the Web Ring to get some hints for this challenge.
category: web
triggers: [objective 4 - recover the web ring, general, sans holiday hack challenge 2022, objective, recover, web, ring]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2022-6bbfaf5d1277
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 4 - Recover the Web Ring

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2022-6bbfaf5d1277.json` (`TECH-393ADA71D6D006B0`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 4 - Recover the Web Ring
- general
- SANS Holiday Hack Challenge 2022

## Steps

### 1. PROCEDURE :

My first thought was to try and find a keyboard input that resembles the elven fonts enough to fool the captcha system. After some trial and error, I found that I could unlock Pin1 by entering a string of mmmmmmmmmmmmmmmmmm which only worked since the two pins are white and on the same line. For Pin2 I could see by examining the code, that the input accepts html (There’s a convenient reminder in the code’s inline documentation to filter out html next time). I attempted to use tags to link to ext Documented artifact:

### 2. PROCEDURE : (command 2)

My first thought was to try and find a keyboard input that resembles the elven fonts enough to fool the captcha system. After some trial and error, I found that I could unlock Pin1 by entering a string of mmmmmmmmmmmmmmmmmm which only worked since the two pins are white and on the same line. For Pin2 I could see by examining the code, that the input accepts html (There’s a convenient reminder in the code’s inline documentation to filter out html next time). I attempted to use tags to link to ext Documented artifact: <>

### 3. PROCEDURE : (command 3)

My first thought was to try and find a keyboard input that resembles the elven fonts enough to fool the captcha system. After some trial and error, I found that I could unlock Pin1 by entering a string of mmmmmmmmmmmmmmmmmm which only worked since the two pins are white and on the same line. For Pin2 I could see by examining the code, that the input accepts html (There’s a convenient reminder in the code’s inline documentation to filter out html next time). I attempted to use tags to link to ext Documented artifact: >>

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
