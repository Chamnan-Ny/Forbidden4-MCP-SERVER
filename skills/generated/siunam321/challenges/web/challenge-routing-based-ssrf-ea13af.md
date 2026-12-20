---
id: challenge-routing-based-ssrf-ea13af
name: Routing-based SSRF
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Routing-based SSRF! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [routing-based ssrf, ssrf, unknown, routing-based]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8fa75440d9a7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Routing-based SSRF

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8fa75440d9a7.json` (`TECH-E37EA4554A393AA7`)
**Source validation:** `imported`

## When to use

- Routing-based SSRF
- ssrf
- Unknown

## Steps

### 1. Routing-based SSRF

It is sometimes also possible to use the Host header to launch high-impact, routing-based SSRF attacks. These are sometimes known as "Host header SSRF attacks", and were explored in depth by PortSwigger Research in Cracking the lens: targeting HTTP's hidden attack-surface. Classic SSRF vulnerabilities are usually based on XXE or exploitable business logic that sends HTTP requests to a URL derived from user-controllable input. Routing-based SSRF, on the other hand, relies on exploiting the interm Documented artifact: POST /admin/delete HTTP/1.1 Host: {target_ip} Content-Type: application/x-www-form-urlencoded Content-Length: 53 csrf=6uwuOhW7H12BOLEi8t0iPn1nGq4MtFVj&username=carlos

**Expected:** From: 1 To: 254 Step: 1

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
