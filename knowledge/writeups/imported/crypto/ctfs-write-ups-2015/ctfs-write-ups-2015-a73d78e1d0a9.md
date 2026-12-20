# CSAW QUALS 2015: zer0-day-50

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-821489626E070D9D`
> Repository: ctfs/write-ups-2015
> Original path: csaw-ctf-2015/crypto/zer0-day-50/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/crypto/zer0-day-50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CSAW CTF 2015
**Difficulty:** 

## Description

by x0w1 It looks like a base64 encoded string with '\n' (two printable characters) instead of new lines. Simple one-liner gives us the decoded file: _Evil Corp, we have delivered on our promise as expected. The people of the world who have been enslaved by you have been freed. Your financial data has been destroyed. Any attempts to salvage it will be utterly futile. Face it: you have been owned. We at fsociety will smile as we watch you and your dark souls die. That means any money you owe these pigs has been forgiven by us, your friends at fsociety. The market's opening bell this morning will be the final death knell of Evil Corp. We hope as a new society rises from the ashes that you will

## Concept

by x0w1 It looks like a base64 encoded string with '\n' (two printable characters) instead of new lines. Simple one-liner gives us the decoded file: _Evil Corp, we have delivered on our promise as expected. The people of the world who have been enslaved by you have been freed. Your financial data has been destroyed. Any attempts to salvage it will be utterly futile. Face it: you have been owned. We at fsociety will smile as we watch you and your dark souls die. That means any money you owe these pigs has been forgiven by us, your friends at fsociety. The market's opening bell this morning will be the final death knell of Evil Corp. We hope as a new society rises from the ashes that you will

## Objective

Reproduce the documented solution for CSAW QUALS 2015: zer0-day-50 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

by x0w1 It looks like a base64 encoded string with '\n' (two printable characters) instead of new lines. Simple one-liner gives us the decoded file: _Evil Corp, we have delivered on our promise as expected. The people of the world who have been enslaved by you have been freed. Your financial data has been destroyed. Any attempts to salvage it will be utterly futile. Face it: you have been owned. We at fsociety will smile as we watch you and your dark souls die. That means any money you owe these

```bash
cat eps1.9_zer0-day_b7604a922c8feef666a957933751a074.avi | sed 's/\\n//g' | base64 -d
```

**Expected:** gives us the decoded file: _Evil Corp, we have delivered on our promise as expected.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `csaw-ctf-2015/crypto/zer0-day-50/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/crypto/zer0-day-50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
