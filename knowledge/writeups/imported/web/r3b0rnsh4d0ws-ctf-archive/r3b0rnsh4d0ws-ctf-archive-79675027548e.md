# Fscoiety Login — Nexploit Mini CTF (Web, 200)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0BFAA12D8B04FED7`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/Nexploit-Evil-Corp-2026/Web/nexploitmini_fsociety_login.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/Nexploit-Evil-Corp-2026/Web/nexploitmini_fsociety_login.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** CTF Archive
**Difficulty:** 

## Description

Weak HS256 JWT secret brute-forced → forged admin token → flag from /admin.

## Concept

Weak HS256 JWT secret brute-forced → forged admin token → flag from /admin.

## Objective

Reproduce the documented solution for Fscoiety Login — Nexploit Mini CTF (Web, 200) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon
- Exploit steps

## Tools

python, hashcat

## Phases

### recon: Recon

Login page is a styled terminal. Client JS POSTs JSON {"username","password"} to /login and prints the JSON response (no client-side logic). GET /admin → {"error":"missing bearer token"} (needs Authorization: Bearer ). OPTIONS /login → Allow: POST, OPTIONS, server Werkzeug/3.1.8 Python/3.11.15 (Flask). Hint: "user is the main character of fsociety remove their surname" → Elliot Alderson → username elliot.

### exploitation: Exploit steps

1. Login as elliot / password123 (found by brute-forcing common passwords): POST /login {"username":"elliot","password":"password123"} → {"message":"login successful","token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VybmFtZSI6ImVsbGlvdCIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzg1Nzc1MTM5fQ.JCfocnLqyTXzL464j1U5Km0tAyP7UK8mQ6SO7kOy-PA"} 2. Decode JWT: header {"alg":"HS256","typ":"JWT"}, payload {"username":"elliot","role":"user","exp":...}. HS256 signed. 3. Crack secret: <REDACTED_SECRET> rejected ("The specified

## Lessons Learned

- Weak JWT secret (corp123) → full account takeover / privilege escalation.
- alg=none was blocked; only HS256 allowed.
- Themed wordlist + hashcat rockyou-30000.rule cracked the secret fast.
- Password was a common weak one (password123); username derived from the Mr. Robot hint.

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/Nexploit-Evil-Corp-2026/Web/nexploitmini_fsociety_login.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/Nexploit-Evil-Corp-2026/Web/nexploitmini_fsociety_login.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
