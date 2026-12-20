---
id: challenge-get-ahead-31fc96
name: GET aHEAD
description: Welcome to my another writeup! In this picoGym challenge, you'll learn: HTTP HEAD method! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [get ahead, general, unknown, get, ahead]
tools: [curl, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-67eec8f70968
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# GET aHEAD

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-67eec8f70968.json` (`TECH-C7E44E7B6FF2DB07`)
**Source validation:** `imported`

## When to use

- GET aHEAD
- general
- Unknown

## Steps

### 1. Find the flag

Home page: View source page: In here, we see there are 2 forms, and they both sending a POST request to index.php. When we click those buttons, it'll change the background color to red or blue: Seems nothing right? In the challenge's title, it has a hint: HEAD HTTP method. The HTTP HEAD method requests the headers that would be returned if the HEAD request's URL was instead requested with the HTTP GET method. For example, if a URL might produce a large download, a HEAD request could read its Con

**Expected:** [...] [...] [...] ... ┌[siunam♥earth]-(~/ctf/picoGym/Web-Exploitation)-[2023.03.03|16:43:47(HKT)] └> curl -I http://mercury.picoctf.net:15931/ HTTP/1.1 200 OK flag: <REDACTED_FLAG> Content-type: text/html; charset=UTF-8

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
