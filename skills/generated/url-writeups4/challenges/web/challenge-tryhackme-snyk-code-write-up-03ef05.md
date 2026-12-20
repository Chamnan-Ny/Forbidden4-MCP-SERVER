---
id: challenge-tryhackme-snyk-code-write-up-03ef05
name: TryHackMe | Snyk Code | Write-Up
description: > Source: https://blog.michweb.de/2024/06/22/tryhackme-snyk-code-write-up/ June 22, 2024 The _Snyk Code_ room hosted by TryHackMe walks through securing code with Snyk – a junior application security engineer’s journey. More details can be found here: <https://tryhackme.com/r/room/snykcode> For readability, I do not include the room’s informational texts for each task. * * * Table of Contents Toggle
category: web
triggers: [tryhackme snyk code write-up, web, tryhackme, snyk, code, write-up]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-4ac80026a9f8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe | Snyk Code | Write-Up

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-4ac80026a9f8.json` (`TECH-2FBB8C8E650323FA`)
**Source validation:** `imported`

## When to use

- TryHackMe | Snyk Code | Write-Up
- web

## Steps

### 1. Introduction

### Let’s say hi to Jessica, who will help us! Answer: _none_ * * *

**Expected:** Section objective confirmed.

### 2. Jessica is back!

### Ready? Let’s get going! Answer: _none_ * * *

**Expected:** Section objective confirmed.

### 3. Understanding Code Security Risks

### How many dependencies do we have for this new feature? Answer: `3` * * *

**Expected:** Section objective confirmed.

### 4. Getting Started With Snyk Code

### How many vulnerabilities are flagged on the search-feature.js file? Answer: `4` ### How many high-severity vulnerabilities are flagged on the search-feature.js file? Answer: `2` ### What are the two medium-severity vulnerabilities flagged on the search-feature.js file? (in alphabetical order) Answer: `Cross-Site Request Forgery, Information Exposure` * * *

**Expected:** Section objective confirmed.

### 5. Diving Deeper Into Vulnerabilities

### What is the CWE for Cross-site Scripting? Answer: `CWE-79` ### What is the CWE for SQL injection? Answer: `CWE-89` ### What is the unsanitised user input in the chat-controller.js file? Answer: `searchTerm` * * *

**Expected:** Section objective confirmed.

### 6. Remediating Vulnerabilities

### What is the new vulnerability introduced with the XSS fix? Answer: `Allocation of resources without limits or throttling` ### Which Express method is used to fix the XSS vulnerability in the code snippet? Answer: `res.render` ### What is the updated code in the code snippet using to fix the SQL injection? Answer: `parameterised queries` * * *

**Expected:** Section objective confirmed.

### 7. CI/CD Pipelines Automation & Continuous Monitoring

### Establishing sensible alert thresholds in continuous monitoring practices involves considering the severity, frequency, and rate of change of vulnerabilities. (y/n) Answer: `y` * * *

**Expected:** Section objective confirmed.

### 8. Establishing Best Practices

### Which OWASP framework serves as a guide to strengthen the relationship between development teams and information security teams? Answer: `OWASP Security Shampion Playbook` ### Well done Jessica, she did it again! Answer: _none_ * * * That concludes this room. I haven’t used Snyk before, and even if I never will professionally, I think it is still very useful to know what it can do! [Uncategorized](https://blog.michweb.de/category/uncategorized/) | Tags: [TryHackMe](https://blog.michweb.de/tag/tryhackme/)

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
