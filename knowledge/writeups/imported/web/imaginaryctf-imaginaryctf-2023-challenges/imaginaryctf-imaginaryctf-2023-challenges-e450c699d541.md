# blank

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8947D70883F960F9`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Web/blank/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Web/blank/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

I asked ChatGPT to make me a website. It refused to make it vulnerable so I added a little something to make it interesting. I might have forgotten something though...

## Concept

I asked ChatGPT to make me a website. It refused to make it vulnerable so I added a little something to make it interesting. I might have forgotten something though...

## Objective

Reproduce the documented solution for blank and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

"Normal" SQLi payloads should fail becuase the database is blank (as can be seen from the lack of initialization in the code) The credentials admin and " union select 1,1,1 from sqlite_master /* will make the server think that this username/password pair returned an user, even though the database is really blank.

**Expected:** returned an user, even though the database is really blank.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Web/blank/README.md`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Web/blank/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
