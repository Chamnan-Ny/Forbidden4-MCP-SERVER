# Remix — Black Hat MEA Finals CTF 2025 Web Challenge Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82B55E1126A9A8FB`
> Repository: local/ctf-hunter-medium-ehstv0d1-cd0c54a94f
> Original path: /tmp/ctf-hunter-medium-ehstv0d1/writeup.md
> Source: https://medium.com/@0x-professor/remix-black-hat-mea-finals-ctf-2025-web-challenge-writeup-b3aaeb35ae5f
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** CTF Hunter Medium Ehstv 0 D 1 Cd 0 C 54 A 94 F
**Difficulty:** 

## Description

https://0x-professor.medium.com/?source=post_page---byline--b3aaeb35ae5f------------------------------------------ 5 min read Dec 2, 2025 _A deep dive into chaining Next.js vulnerabilities for XSS and cookie exfiltration_

## Concept

I discovered four distinct vulnerabilities that could be chained together:

## Objective

Reproduce the documented solution for Remix — Black Hat MEA Finals CTF 2025 Web Challenge Writeup and recover the flag.

## Prerequisites

- First, I registered an attacker account to interact with the API: import requests import urllib.parse BASE_URL = "http://challenge-url" session = requests.Session()

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Reconnaissance
- Step 1: Setting Up the Attack Environment
- Step 3: Triggering the Exploit Chain
- Attack Flow Visualization

## Phases

### recon: Initial Reconnaissance

After examining the challenge environment, I identified: Frontend/Backend: Next.js 15.5.6 with React 19.1.0 Bot: Puppeteer (headless Chrome) for simulating admin visits Sandboxing: nsjail with --disable_clone_newnet (shared network namespace) The shared network configuration was crucial it meant the bot could access internal API endpoints, but outbound internet connections were blocked. This constraint would shape my exfiltration strategy.

### exploitation: Step 1: Setting Up the Attack Environment

First, I registered an attacker account to interact with the API: import requests import urllib.parse BASE_URL = "http://challenge-url" session = requests.Session()

### exploitation: Step 3: Triggering the Exploit Chain

With the malicious interaction created, I used the path traversal vulnerability to trick the bot:

### exploitation: Attack Flow Visualization

The complete attack chain flows through these stages: ┌─────────────────────────────────────────────────────────────────────┐ │ 1. INJECTION PHASE │ │ Create malicious interaction with: │ │ • isDraft: true (enables draft rendering) │ │ • draft: { dangerouslySetInnerHTML: { html: XSS } } │ └─────────────────────────────────────────────────────────────────────┘ ↓ ┌─────────────────────────────────────────────────────────────────────┐ │ 2. DELIVERY PHASE │ │ Trigger bot to visit: /remix/..%2Fintera

## Source

- Repository: `local/ctf-hunter-medium-ehstv0d1-cd0c54a94f`
- Path: `/tmp/ctf-hunter-medium-ehstv0d1/writeup.md`
- Commit: ``
- URL: https://medium.com/@0x-professor/remix-black-hat-mea-finals-ctf-2025-web-challenge-writeup-b3aaeb35ae5f

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
