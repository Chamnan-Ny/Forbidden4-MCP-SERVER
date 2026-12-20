---
id: challenge-blind-ssrf-with-out-of-band-detection-f19651
name: Blind SSRF with out-of-band detection
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Blind SSRF with out-of-band detection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [blind ssrf with out-of-band detection, ssrf, unknown, blind, out-of-band, detection]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-13b8d87cb473
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Blind SSRF with out-of-band detection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-13b8d87cb473.json` (`TECH-1EEC715FA9E062E3`)
**Source validation:** `imported`

## When to use

- Blind SSRF with out-of-band detection
- ssrf
- Unknown

## Steps

### 1. Exploitation

Home page: After poking around at the web application, I found nothing we can test with. Let's take a look at the "hidden" things.

### 2. How to find and exploit blind SSRF vulnerabilities

The most reliable way to detect blind SSRF vulnerabilities is using out-of-band (OAST) techniques. This involves attempting to trigger an HTTP request to an external system that you control, and monitoring for network interactions with that system. The easiest and most effective way to use out-of-band techniques is using Burp Collaborator. You can use Burp Collaborator to generate unique domain names, send these in payloads to the application, and monitor for any interaction with those domains.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
