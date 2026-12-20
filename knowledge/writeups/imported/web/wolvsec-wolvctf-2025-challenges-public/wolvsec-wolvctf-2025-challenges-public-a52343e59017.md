# javascript puzzle1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D3A3C43E99F695E`
> Repository: WolvSec/WolvCTF-2025-Challenges-Public
> Original path: web/javascript_puzzle1/solution/solve.md
> Source: https://github.com/WolvSec/WolvCTF-2025-Challenges-Public/blob/3dcf56bfae15d1f8abc73174dbcade8e4ad0361b/web/javascript_puzzle1/solution/solve.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** WolvCTF 2025 Challenges Public
**Difficulty:** 

## Description

The solution is to make an HTTP request like this: The express library will make req.query.username look something like: Then, when this code runs: it will try to call username.toString() to get a string form of the object. However, since we have overwritten the builtin toString() function with a string value, that attempt will throw an exception. The exception then yields the flag.

## Concept

The solution is to make an HTTP request like this: The express library will make req.query.username look something like: Then, when this code runs: it will try to call username.toString() to get a string form of the object. However, since we have overwritten the builtin toString() function with a string value, that attempt will throw an exception. The exception then yields the flag.

## Objective

Reproduce the documented solution for javascript puzzle1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
http:///?username[toString]=some-text

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
{
  "toString": "some-text"
}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
const output = 'Hello ' + username

## Source

- Repository: `WolvSec/WolvCTF-2025-Challenges-Public`
- Path: `web/javascript_puzzle1/solution/solve.md`
- Commit: `3dcf56bfae15d1f8abc73174dbcade8e4ad0361b`
- URL: https://github.com/WolvSec/WolvCTF-2025-Challenges-Public/blob/3dcf56bfae15d1f8abc73174dbcade8e4ad0361b/web/javascript_puzzle1/solution/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
