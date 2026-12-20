# Baking (warmup, 1088 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D9AC93B399C1BCA`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_huntress_ct/warmup_baking/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_huntress_ct/warmup_baking/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2023 Huntress Ct
**Difficulty:** 

## Description

On the website you have an oven with different items to choose from, one being Magic Cookies. Choose Magic Cookies and use Inspect to bring up the dev tools. You need to change the cookie date to get the cookies to finish baking. The cookie value is in base64. eyJyZWNpcGUiOiAiTWFnaWMgQ29va2llcyIsICJ0aW1lIjogIjEwLzEyLzIwMjMsIDEzOjU5OjEwIn0= Converts to {"recipe": "Magic Cookies", "time": "10/12/2022, 13:29:27"} Change the date to 2022 and paste the base64 code back into the cookie in the dev tools. eyJyZWNpcGUiOiAiTWFnaWMgQ29va2llcyIsICJ0aW1lIjogIjEwLzEyLzIwMjIsIDEzOjI5OjI3In0= Refresh the page and you will get the flag.

## Concept

On the website you have an oven with different items to choose from, one being Magic Cookies. Choose Magic Cookies and use Inspect to bring up the dev tools. You need to change the cookie date to get the cookies to finish baking. The cookie value is in base64. eyJyZWNpcGUiOiAiTWFnaWMgQ29va2llcyIsICJ0aW1lIjogIjEwLzEyLzIwMjMsIDEzOjU5OjEwIn0= Converts to {"recipe": "Magic Cookies", "time": "10/12/2022, 13:29:27"} Change the date to 2022 and paste the base64 code back into the cookie in the dev tools. eyJyZWNpcGUiOiAiTWFnaWMgQ29va2llcyIsICJ0aW1lIjogIjEwLzEyLzIwMjIsIDEzOjI5OjI3In0= Refresh the page and you will get the flag.

## Objective

Reproduce the documented solution for Baking (warmup, 1088 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

On the website you have an oven with different items to choose from, one being Magic Cookies. Choose Magic Cookies and use Inspect to bring up the dev tools. You need to change the cookie date to get the cookies to finish baking. The cookie value is in base64. eyJyZWNpcGUiOiAiTWFnaWMgQ29va2llcyIsICJ0aW1lIjogIjEwLzEyLzIwMjMsIDEzOjU5OjEwIn0= Converts to {"recipe": "Magic Cookies", "time": "10/12/2022, 13:29:27"} Change the date to 2022 and paste the base64 code back into the cookie in the dev tool

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_huntress_ct/warmup_baking/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_huntress_ct/warmup_baking/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
