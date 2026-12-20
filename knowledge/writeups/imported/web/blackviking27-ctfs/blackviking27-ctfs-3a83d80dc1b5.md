# 0xSSRF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2AFEB2DB1F0F821D`
> Repository: blackviking27/CTFs
> Original path: HeroCTF 2021/0xSSRF_writeup.md
> Source: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/HeroCTF%202021/0xSSRF_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** HeroCTF 2021
**Difficulty:** 

## Description

This gives us an service which gives the ability to make the request to another website only using the http protocol. We can also see the Get Flag button on the navbar which redirects us to the flag but we get a message saying that we are not from the localhost. So we need SSRF to the localhost, but if you try http://127.0.0.1:3000/flag we don't get the flag. You can try various bypass for this, the one I used was http://0:3000/flag and this gave me the flag

## Concept

This gives us an service which gives the ability to make the request to another website only using the http protocol. We can also see the Get Flag button on the navbar which redirects us to the flag but we get a message saying that we are not from the localhost. So we need SSRF to the localhost, but if you try http://127.0.0.1:3000/flag we don't get the flag. You can try various bypass for this, the one I used was http://0:3000/flag and this gave me the flag

## Objective

Reproduce the documented solution for 0xSSRF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

This gives us an service which gives the ability to make the request to another website only using the http protocol. We can also see the Get Flag button on the navbar which redirects us to the flag but we get a message saying that we are not from the localhost. So we need SSRF to the localhost, but if you try http://127.0.0.1:3000/flag we don't get the flag. You can try various bypass for this, the one I used was http://0:3000/flag and this gave me the flag

**Expected:** gives us an service which gives the ability to make the request to another website only using the http protocol.

## Source

- Repository: `blackviking27/CTFs`
- Path: `HeroCTF 2021/0xSSRF_writeup.md`
- Commit: `0d046ea37c80546455805106ad6c6e520049f9c9`
- URL: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/HeroCTF%202021/0xSSRF_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
