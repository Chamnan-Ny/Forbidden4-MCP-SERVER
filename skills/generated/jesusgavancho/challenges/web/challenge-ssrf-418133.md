---
id: challenge-ssrf-418133
name: SSRF
description: Room Brief In this room, you'll learn what an SSRF is, what kind of impact they can have, you'll view some example SSRF attacks, how you can discover SSRF vulnerabilities, how to circumvent input rules and then we have a practice for you against with to try your newfound skills. What is an SSRF? SSRF stands for Server-Side Request Forgery. It's a vulnerability that allows a malicious user to cause the webserver to make an additional or edited HTTP request to the resource of the attacker's choosing. Types of SSRF There are two types of SSRF vulnerability; the first is a regular SSRF where data 
category: web
triggers: [ssrf, unknown]
tools: [burpsuite, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-1b0bddfe6a72
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SSRF

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-1b0bddfe6a72.json` (`TECH-F3C1F289290E0A36`)
**Source validation:** `imported`

## When to use

- SSRF
- Unknown

## Steps

### 1. SSRF Examples

Click the View Site button, which will take you through some common SSRF examples, how to exploit them and even a simulation to see if you can take advantage of an SSRF vulnerability using what you've learnt. Instructions The below example shows how the attacker can have complete control over the page requested by the webserver. The Expected Request is what the website.thm server is expecting to receive, with the section in red being the URL that the website will fetch for the information. The a Documented artifact: https://website.thm/item/2?server=server.website.thm/flag?id=9 404 Not Found nginx 1.18 Server Requesting: https://server.website.thm/flag?id=9.website.thm/api/item?id=2

**Expected:** shows how the attacker can have complete control over the page requested by the webserver.

### 2. SSRF Examples (command 2)

Click the View Site button, which will take you through some common SSRF examples, how to exploit them and even a simulation to see if you can take advantage of an SSRF vulnerability using what you've learnt. Instructions The below example shows how the attacker can have complete control over the page requested by the webserver. The Expected Request is what the website.thm server is expecting to receive, with the section in red being the URL that the website will fetch for the information. The a Documented artifact: https://website.thm/item/2?server=server.website.thm/flag?id=9&x Flag ID: 9 Found! <REDACTED_FLAG> Server Requesting: https://server.website.thm/flag?id=9&x.website.thm/api/item?id=2

**Expected:** shows how the attacker can have complete control over the page requested by the webserver.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
