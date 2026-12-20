# findme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FF8FBCB89CCD1F0D`
> Repository: snwau/picoCTF-2023-Writeup
> Original path: Web Exploitation/findme/findme.md
> Source: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/Web%20Exploitation/findme/findme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

100 points Category: Web Exploitation Tags : #redirect

## Concept

100 points Category: Web Exploitation Tags : #redirect

## Objective

Reproduce the documented solution for findme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings

## Phases

### exploitation: Solution

Logging in to the website within Chrome using the Developer Tools : 1. Chrome > View > Developer > Developer Tools 2. Network tab 3. Tick 'Preserve Log' Showed a number of redirections occurring in the logged request : http://saturn.picoctf.net:63084/login http://saturn.picoctf.net:63084/next-page/id=cGljb0NURntwcm94aWVzX2Fs http://saturn.picoctf.net:63084/next-page/id=bF90aGVfd2F5X2RmNDRjOTRjfQ== http://saturn.picoctf.net:63084/home http://saturn.picoctf.net:63084/public/css/tacit-css.min.css E

**Expected:** Showed a number of redirections occurring in the logged request : http://saturn.

## Source

- Repository: `snwau/picoCTF-2023-Writeup`
- Path: `Web Exploitation/findme/findme.md`
- Commit: `a0564b2c6a2df9d4aee70d9b635f44655a367300`
- URL: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/Web%20Exploitation/findme/findme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
