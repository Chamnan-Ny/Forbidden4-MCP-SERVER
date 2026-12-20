---
id: challenge-bypassing-access-controls-via-http-2-request-tunnelling-14c242
name: Bypassing access controls via HTTP/2 request tunnelling
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Bypassing access controls via HTTP/2 request tunnelling! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆
category: web
triggers: [bypassing access controls via http 2 request tunnelling, general, unknown, bypassing, access, controls, http, request, tunnelling]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-028de5331e35
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Bypassing access controls via HTTP/2 request tunnelling

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-028de5331e35.json` (`TECH-ECF1C631F1DBA596`)
**Source validation:** `imported`

## When to use

- Bypassing access controls via HTTP/2 request tunnelling
- general
- Unknown

## Steps

### 1. Leaking internal headers via HTTP/2 request tunnelling

When request tunnelling is your only option, you won't be able to leak internal headers using the technique we covered in one of our earlier labs, but HTTP/2 downgrading enables an alternative solution. You can potentially trick the front-end into appending the internal headers inside what will become a body parameter on the back-end. Let's say we send a request that looks something like this: In this case, both the front-end and back-end agree that there is only one request. What's interesting Documented artifact: POST /comment HTTP/1.1 Host: vulnerable-website.com Content-Type: application/x-www-form-urlencoded Content-Length: 200 comment=X-Internal-Header: secretContent-Length: 3 x=1

**Expected:** The result is a comment parameter with the internal headers as its value.

### 2. Non-blind request tunnelling using HEAD

Blind request tunnelling can be tricky to exploit, but you can occasionally make these vulnerabilities non-blind by using HEAD requests. Responses to HEAD requests often contain a content-length header even though they don't have a body of their own. This normally refers to the length of the resource that would be returned by a GET request to the same endpoint. Some front-end servers fail to account for this and attempt to read in the number of bytes specified in the header regardless. If you su Documented artifact: X-SSL-VERIFIED: 0 X-SSL-CLIENT-CN: null X-FRONTEND-KEY: 9724970995215272

**Expected:** returned by a GET request to the same endpoint.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
