---
id: challenge-m-three-sixty-five-challenge-group-507-solves-50-points-bbbaa9
name: M Three Sixty Five (challenge-group, 507 solves, 50 points)
description: M Three Sixty Five - General Info* Welcome to our hackable M365 tenant! Can you find any juicy details, like perhaps the street address this organization is associated with?* Googled aadinternals powershell to find commands to help with the challenge. I am able to use most Linux commands but can't find anything using grep. Using Get-AADIntTenantDetails you get he flag for part 1. <REDACTED_FLAG> M Three Sixty Five - Conditional Access* This tenant looks to have some odd Conditional Access Policies. Can you find a weird one?* Using Get-AADIntConditionalAccessPolicies you get the flag for part 2
category: misc
triggers: [m three sixty five challenge-group 507 solves 50 points, general, unknown, three, sixty, five, challenge-group, solves, points]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-03397da5ded7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# M Three Sixty Five (challenge-group, 507 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-03397da5ded7.json` (`TECH-4D5307F7FDCA0F06`)
**Source validation:** `imported`

## When to use

- M Three Sixty Five (challenge-group, 507 solves, 50 points)
- general
- Unknown

## Steps

### 1. Solution

M Three Sixty Five - General Info* Welcome to our hackable M365 tenant! Can you find any juicy details, like perhaps the street address this organization is associated with?* Googled aadinternals powershell to find commands to help with the challenge. I am able to use most Linux commands but can't find anything using grep. Using Get-AADIntTenantDetails you get he flag for part 1. <REDACTED_FLAG> M Three Sixty Five - Conditional Access* This tenant looks to have some odd Co

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
