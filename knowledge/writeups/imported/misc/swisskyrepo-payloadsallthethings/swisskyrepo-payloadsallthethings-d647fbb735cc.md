# MFA Bypasses

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FE85B7AE1A5E6E8F`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: Account Takeover/mfa-bypass.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Account%20Takeover/mfa-bypass.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Response Manipulation Status Code Manipulation 2FA Code Leakage in Response JS File Analysis 2FA Code Reusability Lack of Brute-Force Protection Missing 2FA Code Integrity Validation CSRF on 2FA Disabling Password Reset Disable 2FA Backup Code Abuse Clickjacking on 2FA Disabling Page Enabling 2FA doesn't expire Previously active Sessions Bypass 2FA by Force Browsing Bypass 2FA with null or 000000 Bypass 2FA with array

## Concept

Rare but some JS Files may contain info about the 2FA Code, worth giving a shot

## Objective

Reproduce the documented solution for MFA Bypasses and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Bypass 2FA with array

## Tools

file

## Phases

### exploitation: Bypass 2FA with array

Perform the documented Bypass 2FA with array step.

Documented artifact:
{
    "otp":[
        "1234",
        "1111",
        "1337", // GOOD OTP
        "2222",
        "3333",
        "4444",
        "5555"
    ]
}

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `Account Takeover/mfa-bypass.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Account%20Takeover/mfa-bypass.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
