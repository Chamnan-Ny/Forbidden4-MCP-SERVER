# Empty Website

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-551B17D066CFD442`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/04 - SitoVuoto/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/04%20-%20SitoVuoto/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This website appears to be empty. Where could the flag be?

## Concept

This website appears to be empty. Where could the flag be?

## Objective

Reproduce the documented solution for Empty Website and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 - Analyze the HTML Source
- Step 1 - Analyze the HTML Source (command 2)

## Tools

curl, file

## Phases

### exploitation: Step 1 - Analyze the HTML Source

curl http://vuoto.challs.olicyber.it/ | grep -i "flag" echo "=== $url ===" curl -s "http://vuoto.challs.olicyber.it/$url" | grep -i "flag" done

Documented artifact:
### Step 4 - Assemble the Flag

By combining the three parts found in the HTML, CSS, and JavaScript
files, we obtain the complete flag:

    flag{...}

### Alternative Command (All-in-One)

**Expected:** Inside the HTML source there is a comment containing the **first part**
of the flag:
...
### Step 2 - Analyze the CSS File
...
The CSS file contains a comment with the **second part** of the flag:
...
### Step 3 - Analyze the JavaScript File
...
The JavaScript file contains a comment with the **third part** of the
flag:

### exploitation: Step 1 - Analyze the HTML Source (command 2)

curl http://vuoto.challs.olicyber.it/ | grep -i "flag" echo "=== $url ===" curl -s "http://vuoto.challs.olicyber.it/$url" | grep -i "flag" done

**Expected:** Inside the HTML source there is a comment containing the **first part**
of the flag:
...
### Step 2 - Analyze the CSS File
...
The CSS file contains a comment with the **second part** of the flag:
...
### Step 3 - Analyze the JavaScript File
...
The JavaScript file contains a comment with the **third part** of the
flag:

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/04 - SitoVuoto/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/04%20-%20SitoVuoto/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
