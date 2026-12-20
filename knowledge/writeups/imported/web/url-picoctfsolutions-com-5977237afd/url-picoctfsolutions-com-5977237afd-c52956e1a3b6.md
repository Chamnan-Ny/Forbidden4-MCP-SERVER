# Old Sessions picoCTF 2026 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C90C60ED2AC40D53`
> Repository: url/picoctfsolutions-com-5977237afd
> Original path: https://picoctfsolutions.com/picoctf-2026-old-sessions
> Source: https://picoctfsolutions.com/picoctf-2026-old-sessions
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

Proper session timeout controls are critical for securing user accounts. If a user logs in on a public computer but doesn't log out, and session expiration dates are misconfigured, the session may remain active indefinitely, allowing an attacker to access the account without ever knowing the password. This challenge wraps that idea around a debug endpoint that leaks every active session token in the database. Find the admin's stale token, replay it as a cookie, and the application authenticates you as admin. Setup Launch the challenge instance and open the web application in a browser. Register an account or sign in with the test credentials so you can see what an authenticated session looks like. Open DevTools, switch to the Application/Storage tab, and note the name of the session cookie the server sets after login (typically session, sessionid, or PHPSESSID). bash

## Concept

Proper session timeout controls are critical for securing user accounts. If a user logs in on a public computer but doesn't log out, and session expiration dates are misconfigured, the session may remain active indefinitely, allowing an attacker to access the account without ever knowing the password. This challenge wraps that idea around a debug endpoint that leaks every active session token in the database. Find the admin's stale token, replay it as a cookie, and the application authenticates you as admin. Setup Launch the challenge instance and open the web application in a browser. Register an account or sign in with the test credentials so you can see what an authenticated session looks like. Open DevTools, switch to the Application/Storage tab, and note the name of the session cookie the server sets after login (typically session, sessionid, or PHPSESSID). bash

## Objective

Reproduce the documented solution for Old Sessions picoCTF 2026 Solution and recover the flag.

## Prerequisites

- Flask Session DecoderDecode Flask / itsdangerous session cookies. Splits payload, decompresses zlib, parses JSON, and verifies the HMAC signature when given the secret.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

gobuster, ffuf, feroxbuster, burpsuite, sqlmap, curl, file, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. Cookie-based session theft is the same primitive used in Cookie Monster Secret Recipe and is closely related to Fool the Lockout . For a deeper walkthrough of how cookies and JWTs hold sessions together, see the Cookie and JWT attacks for CTF post. 1. Step 1Register, log in, and check /sessionsObservationThe description mentions a debug endpoint that leaks session tokens. An authenticated request to /sessions

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-5977237afd`
- Path: `https://picoctfsolutions.com/picoctf-2026-old-sessions`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2026-old-sessions

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
