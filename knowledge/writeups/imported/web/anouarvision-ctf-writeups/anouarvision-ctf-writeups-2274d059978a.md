# Rick Roller

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B4FA4AF2FDE1CD6`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/07 - RickRoller/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/07%20-%20RickRoller/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Someone sent me this link but I keep getting redirected to a strange video. Can you tell me why? A simple page with a button that promises to win a flag, but always redirects to a Rick Astley video. The flag exists but the browser doesn't show it.

## Concept

When visiting the site, you access a page with a "WIN!" button that points to get_flag.php. Clicking it, the browser immediately redirects to: A classic Rick Roll. The flag is never visible (at least not with the browser). The PHP server essentially executes this:

## Objective

Reproduce the documented solution for Rick Roller and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — HTTP Behavior Analysis
- Step 1 — HTTP Behavior Analysis (command 2)
- Step 3 — Exploit via curl

## Tools

burpsuite, curl

## Phases

### analysis: Step 1 — HTTP Behavior Analysis

When visiting the site, you access a page with a "WIN!" button that points to get_flag.php. Clicking it, the browser immediately redirects to: A classic Rick Roll. The flag is never visible (at least not with the browser). The PHP server essentially executes this:

Documented artifact:
https://www.youtube.com/watch?v=dQw4w9WgXcQ

### analysis: Step 1 — HTTP Behavior Analysis (command 2)

When visiting the site, you access a page with a "WIN!" button that points to get_flag.php. Clicking it, the browser immediately redirects to: A classic Rick Roll. The flag is never visible (at least not with the browser). The PHP server essentially executes this:

```php
echo "flag{...}";
header("Location: https://www.youtube.com/watch?v=dQw4w9WgXcQ");
```

### exploitation: Step 3 — Exploit via curl

Simply use curl with the -i flag to see both headers and response body, without automatically following redirects: Output: The flag appears in the body of the 302 response, ignored by the browser but perfectly readable with curl.

```bash
curl -i http://roller.challs.olicyber.it/get_flag.php
```

**Expected:** HTTP/1.1 302 Found
Content-Length: 30
Content-Type: text/html; charset=UTF-8
Date: Wed, 11 Mar 2026 21:10:47 GMT
Location: https://www.youtube.com/watch?v=dQw4w9WgXcQ
Server: Apache/2.4.56 (Debian)
X-Powered-By: PHP/8.0.30

flag{...}

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/07 - RickRoller/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/07%20-%20RickRoller/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
