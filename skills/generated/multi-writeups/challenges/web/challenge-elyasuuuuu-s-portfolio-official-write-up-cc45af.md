---
id: challenge-elyasuuuuu-s-portfolio-official-write-up-cc45af
name: Elyasuuuuu's Portfolio — Official Write-up
description: This room simulates the opening phase of a web penetration test against a live link-in-bio portfolio. There is no AttackBox or target machine to deploy — everything runs in your browser against a real website. Your goal is to recover 11 flags in the format ELY{...} using standard recon techniques: viewing source code, checking common files, inspecting HTTP responses, using developer tools, and interacting with hidden features on the page. Brute-forcing directories or hammering the site with automated fuzzing is unnecessary. Think like an analyst doing careful, manual enumeration first.
category: web
triggers: [elyasuuuuu s portfolio official write-up, general, tryhackme, elyasuuuuu, portfolio, official, write-up]
tools: [burpsuite, curl, strings, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: elyasuuuuu-write-up-5e9bdbac61e8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Elyasuuuuu's Portfolio — Official Write-up

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `elyasuuuuu-write-up-5e9bdbac61e8.json` (`TECH-4CB6CBC656F25BD3`)
**Source validation:** `imported`

## When to use

- Elyasuuuuu's Portfolio — Official Write-up
- general
- TryHackMe

## Steps

### 1. Recon Methodology

A sensible order for this room: 1. Passive inspection — view source, read robots.txt, follow disallowed paths 2. HTTP analysis — check response headers, not just bodies 3. Client-side review — open DevTools and read what the frontend logs 4. Interactive discovery — find the hidden terminal and explore its filesystem 5. UI tricks — selection, clicks, and easter eggs in the page layout Each TryHackMe task maps to one flag. Work through them in order if you are new to web recon.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
