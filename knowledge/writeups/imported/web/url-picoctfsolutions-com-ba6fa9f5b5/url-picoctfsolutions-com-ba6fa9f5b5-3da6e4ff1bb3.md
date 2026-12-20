# Who are you? picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E7045D606E39F97`
> Repository: url/picoctfsolutions-com-ba6fa9f5b5
> Original path: https://picoctfsolutions.com/picoctf-2021-who-are-you
> Source: https://picoctfsolutions.com/picoctf-2021-who-are-you
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Only those who use the official PicoBrowser are allowed on this site. Setup Remote Access the challenge URL and observe what the server demands. bash

## Concept

Only those who use the official PicoBrowser are allowed on this site. Setup Remote Access the challenge URL and observe what the server demands. bash

## Objective

Reproduce the documented solution for Who are you? picoCTF 2021 Solution and recover the flag.

## Prerequisites

- Flask Session DecoderDecode Flask / itsdangerous session cookies. Splits payload, decompresses zlib, parses JSON, and verifies the HMAC signature when given the secret.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

curl, strings, whois

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Set the User-Agent to picobrowserObservationThe description says only the official PicoBrowser is allowed on the site. That is a User-Agent check, and setting the header to picobrowser is the first gate.The server checks User-Agent first. Set it to picobrowser. Each failed check returns the next requirement in plain text.bashcurl --user-agent "picobrowser" http://mercury.picoctf.net: /What didn't wor

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-ba6fa9f5b5`
- Path: `https://picoctfsolutions.com/picoctf-2021-who-are-you`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-who-are-you

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
