# picoCTF 2017 : what-is-web-20

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E78B0E66C054EEF`
> Repository: ctfs/write-ups-2017
> Original path: picoctf-2017/web-exploitation/what-is-web-20/README.md
> Source: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/picoctf-2017/web-exploitation/what-is-web-20/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

A safe rule to follow when attempting CTF web challenges is unless the flag is visible on the website, begin by viewing the source behind the page. To do so, right click and select the view page source option. Great! Doing so, you can see: Copy the first part of the flag (9daca0510ff) into the flag submission box (don't submit yet) and look back at the comments in the HTML source. The last line seems to point you towards the next (2) parts of the flag. A quick Google search will list other file types in webpages as js, css, jpg. Looking at the same source as before, you can see all three of those forms. js (JavaScript) and css (Cascading Style Sheets) are all readable text so parsing won't b

## Concept

A safe rule to follow when attempting CTF web challenges is unless the flag is visible on the website, begin by viewing the source behind the page. To do so, right click and select the view page source option. Great! Doing so, you can see: Copy the first part of the flag (9daca0510ff) into the flag submission box (don't submit yet) and look back at the comments in the HTML source. The last line seems to point you towards the next (2) parts of the flag. A quick Google search will list other file types in webpages as js, css, jpg. Looking at the same source as before, you can see all three of those forms. js (JavaScript) and css (Cascading Style Sheets) are all readable text so parsing won't b

## Objective

Reproduce the documented solution for picoCTF 2017 : what-is-web-20 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

A safe rule to follow when attempting CTF web challenges is unless the flag is visible on the website, begin by viewing the source behind the page. To do so, right click and select the view page source option. Great! Doing so, you can see: Copy the first part of the flag (9daca0510ff) into the flag submission box (don't submit yet) and look back at the comments in the HTML source. The last line seems to point you towards the next (2) parts of the flag. A quick Google search will list other file

Documented artifact:

## Source

- Repository: `ctfs/write-ups-2017`
- Path: `picoctf-2017/web-exploitation/what-is-web-20/README.md`
- Commit: `29056b28ac3afdc026f36f00a597652149ef3225`
- URL: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/picoctf-2017/web-exploitation/what-is-web-20/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
