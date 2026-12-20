# SECCON CTF 2014: REA-JUU WATCH

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86ABE51635F713A5`
> Repository: ctfs/write-ups-2014
> Original path: seccon-ctf-2014/rea-juu-watch/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/rea-juu-watch/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Seccon CTF 2014
**Difficulty:** 

## Description

The URL points to a quiz website. After creating a new account and logging in, it poses six multiple-choice-style questions, one after the other. After answering these we end up at the URL which displays “Game over” as well as our total score. By inspecting the network traffic while opening that last page, we note an Ajax request to where 13337 is our user account ID. The response body contains the username, password, and the total score for that user, all in plain text: Let’s see what happens if we request the data for user with ID 1: After logging in on with username rea-juu and password way\_t0\_f1ag and finishing the quiz, the flag is revealed: <REDACTED_FLAG>.

## Concept

The URL points to a quiz website. After creating a new account and logging in, it poses six multiple-choice-style questions, one after the other. After answering these we end up at the URL which displays “Game over” as well as our total score. By inspecting the network traffic while opening that last page, we note an Ajax request to where 13337 is our user account ID. The response body contains the username, password, and the total score for that user, all in plain text: Let’s see what happens if we request the data for user with ID 1: After logging in on with username rea-juu and password way\_t0\_f1ag and finishing the quiz, the flag is revealed: <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for SECCON CTF 2014: REA-JUU WATCH and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

curl

## Phases

### analysis: Write-up

The URL points to a quiz website. After creating a new account and logging in, it poses six multiple-choice-style questions, one after the other. After answering these we end up at the URL which displays “Game over” as well as our total score. By inspecting the network traffic while opening that last page, we note an Ajax request to where 13337 is our user account ID. The response body contains the username, password, and the total score for that user, all in plain text: Let’s see what happens i

```bash
curl http://reajuu.pwn.seccon.jp/users/chk/13337
{"username":"h1j9fgul","password":"fo1xe2mk","point":0}
```

**Expected:** revealed: <REDACTED_FLAG>.

### analysis: Write-up (command 2)

The URL points to a quiz website. After creating a new account and logging in, it poses six multiple-choice-style questions, one after the other. After answering these we end up at the URL which displays “Game over” as well as our total score. By inspecting the network traffic while opening that last page, we note an Ajax request to where 13337 is our user account ID. The response body contains the username, password, and the total score for that user, all in plain text: Let’s see what happens i

```bash
curl http://reajuu.pwn.seccon.jp/users/chk/1
{"username":"rea-juu","password":"way_t0_f1ag","point":99999}
```

**Expected:** revealed: <REDACTED_FLAG>.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `seccon-ctf-2014/rea-juu-watch/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/rea-juu-watch/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
