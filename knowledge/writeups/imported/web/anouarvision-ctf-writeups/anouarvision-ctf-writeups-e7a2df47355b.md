# Time is Key

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D45C02A59EB670DA`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/16 - TimeIsKey/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/16%20-%20TimeIsKey/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

No time! Quick! Get the flag now! A challenge based on timing attack: the server's response reveals how many flag characters are correct based on the time taken. Notes: The flag contains only lowercase letters and numbers The flag is NOT in standard format → must be wrapped manually in flag{...}

## Concept

The first step is to retrieve the source code of the vulnerable page:

## Objective

Reproduce the documented solution for Time is Key and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Source Code Analysis
- Step 1 — Source Code Analysis (command 2)
- Step 5 — Expected Output

## Tools

curl, python

## Phases

### exploitation: Step 1 — Source Code Analysis

The first step is to retrieve the source code of the vulnerable page:

```bash
curl -s 'http://time-is-key.challs.olicyber.it/index.php?show_source'
```

### exploitation: Step 1 — Source Code Analysis (command 2)

The first step is to retrieve the source code of the vulnerable page:

### analysis: Step 5 — Expected Output

The script tests all 36 characters for each position. For the first position, for example: The pattern is clear: a wrong attempt takes ~0.2s, while each correct character adds exactly ~1 second to the response time, making the spike easy to spot.

**Expected:** [1/6] aaaaaa → 0.19s
  [1/6] baaaaa → 0.18s
  [1/6] caaaaa → 0.20s
  ...
  [1/6] 7aaaaa → 1.21s       ← time spike! Correct character is '7'
  ...
  [1/6] 9aaaaa → 0.19s

[+] Flag finora: 7 (tempo: 1.21s)

  [2/6] 7aaaaa → 1.20s
  [2/6] 7baaaa → 1.19s
  ...
  [2/6] 71aaaa → 2.22s       ← time spike! Correct character is '1'
  ...

[+] Flag finora: 71 (tempo: 2.22s)

  ...

[+] Flag finora: 71m1n6 (tempo: 6.21s)

<REDACTED_FLAG>

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/16 - TimeIsKey/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/16%20-%20TimeIsKey/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
