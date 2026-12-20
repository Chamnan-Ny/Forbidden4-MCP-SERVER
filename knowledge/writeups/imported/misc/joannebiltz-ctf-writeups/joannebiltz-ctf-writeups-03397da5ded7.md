# M Three Sixty Five (challenge-group, 507 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D5307F7FDCA0F06`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: temp/challenge_group_m_three_sixty_five/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/challenge_group_m_three_sixty_five/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

M Three Sixty Five - General Info* Welcome to our hackable M365 tenant! Can you find any juicy details, like perhaps the street address this organization is associated with?* Googled aadinternals powershell to find commands to help with the challenge. I am able to use most Linux commands but can't find anything using grep. Using Get-AADIntTenantDetails you get he flag for part 1. <REDACTED_FLAG> M Three Sixty Five - Conditional Access* This tenant looks to have some odd Conditional Access Policies. Can you find a weird one?* Using Get-AADIntConditionalAccessPolicies you get the flag for part 2. <REDACTED_FLAG> M Three Sixty Five - Teams* We obser

## Concept

M Three Sixty Five - General Info* Welcome to our hackable M365 tenant! Can you find any juicy details, like perhaps the street address this organization is associated with?* Googled aadinternals powershell to find commands to help with the challenge. I am able to use most Linux commands but can't find anything using grep. Using Get-AADIntTenantDetails you get he flag for part 1. <REDACTED_FLAG> M Three Sixty Five - Conditional Access* This tenant looks to have some odd Conditional Access Policies. Can you find a weird one?* Using Get-AADIntConditionalAccessPolicies you get the flag for part 2. <REDACTED_FLAG> M Three Sixty Five - Teams* We obser

## Objective

Reproduce the documented solution for M Three Sixty Five (challenge-group, 507 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

M Three Sixty Five - General Info* Welcome to our hackable M365 tenant! Can you find any juicy details, like perhaps the street address this organization is associated with?* Googled aadinternals powershell to find commands to help with the challenge. I am able to use most Linux commands but can't find anything using grep. Using Get-AADIntTenantDetails you get he flag for part 1. <REDACTED_FLAG> M Three Sixty Five - Conditional Access* This tenant looks to have some odd Co

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `temp/challenge_group_m_three_sixty_five/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/challenge_group_m_three_sixty_five/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
