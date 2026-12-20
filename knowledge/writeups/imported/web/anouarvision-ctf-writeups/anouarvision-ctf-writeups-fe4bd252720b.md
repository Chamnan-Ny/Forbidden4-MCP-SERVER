# Headache

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1020B0300BBAB02B`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/02 - Headache/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/02%20-%20Headache/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

When we load a web page we are communicating with a server, but what does it respond with?

## Concept

When we load a web page we are communicating with a server, but what does it respond with?

## Objective

Reproduce the documented solution for Headache and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Inspect the HTTP headers
- Step 2 — Read the response

## Tools

curl

## Phases

### analysis: Step 1 — Inspect the HTTP headers

To view only the response headers, use curl with the -I flag:

```bash
curl -I http://headache.challs.olicyber.it
```

### analysis: Step 2 — Read the response

Among the response headers there is a non-standard field: Flag, which contains the flag directly.

**Expected:** HTTP/1.1 200 OK
Content-Type: text/html; charset=UTF-8
Date: Sun, 15 Mar 2026 23:27:41 GMT
Flag: flag{...}
Server: Apache/2.4.56 (Debian)
X-Powered-By: PHP/8.0.30

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/02 - Headache/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/02%20-%20Headache/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
