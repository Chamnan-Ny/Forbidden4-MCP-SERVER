# KundalikPay — CTF Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CE5F7C207C6354E2`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: mobile/kundalikpay/writeup/WRITEUP.pdf
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/mobile/kundalikpay/writeup/WRITEUP.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for KundalikPay — CTF Writeup.

## Concept

Public write-up for KundalikPay — CTF Writeup.

## Objective

Reproduce the documented solution for KundalikPay — CTF Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

burpsuite, python, strings, jadx, frida

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** kundalikpay.apk
GET /api/
v1/account/reward

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** otp-dispatch

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** /subscription/activate
txn_ref

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** /subscription/confirm

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
GET /api/v1/account/reward

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** jadx
apktool
Burp Suite
Python 3
requests
cryptography

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `mobile/kundalikpay/writeup/WRITEUP.pdf`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/mobile/kundalikpay/writeup/WRITEUP.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
