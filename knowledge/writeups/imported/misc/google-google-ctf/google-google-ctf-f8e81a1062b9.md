# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5CAF4B6933BB796`
> Repository: google/google-ctf
> Original path: 2025/quals/web-sourceless/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/web-sourceless/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2025
**Difficulty:** 

## Description

Public 2025 write-up for Imported HTML.

## Concept

Reproduce the documented solution for Imported HTML and recover the flag.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
After executing the code the file was stored in `file:///tmp/firefox-userdata/storage/default/https+++terjanq.me^userContextId=6/idb/2774579512mByD.files/1`.

After sending the bot to that URL it would send back the flag: **<REDACTED_FLAG>**

## Unintended solution

Sadly, when puppeteer is run with Firefox it disables multiple security features causing `file://A` and `file://B` be treated
as same-origin!! Specifically, `security.fileuri.strict_origin_policy` is set to false. This is a significant security gap allowing for some serious vulnerabilities if there are any crawles that
use puppeteer with Firefox, for example for PDF rendering.

I never expected this behavior to work so I didn't test for it. But players did and they solved the challenge with variations of this simple
payload:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Note to myself to avoid using puppeteer with Firefox :) I leave it up to the players to report this security issue to puppeteer.

## Source

- Repository: `google/google-ctf`
- Path: `2025/quals/web-sourceless/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/web-sourceless/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
