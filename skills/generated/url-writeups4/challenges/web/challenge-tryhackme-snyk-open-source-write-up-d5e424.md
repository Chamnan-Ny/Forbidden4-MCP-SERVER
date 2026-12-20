---
id: challenge-tryhackme-snyk-open-source-write-up-d5e424
name: TryHackMe | Snyk Open Source | Write-Up
description: > Source: https://blog.michweb.de/2024/06/22/tryhackme-snyk-open-source-write-up/ June 22, 2024 The _Snyk Open Source_ room hosted by TryHackMe walks through securing open-source dependencies with Snyk – a junior application security engineer’s journey. More details can be found here: <https://tryhackme.com/r/room/snykopensource> For readability, I do not include the room’s informational texts for each task. * * * Table of Contents Toggle
category: web
triggers: [tryhackme snyk open source write-up, web, tryhackme, snyk, open, source, write-up]
tools: [curl]
artifacts: [.json]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-1822660187b9
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe | Snyk Open Source | Write-Up

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-1822660187b9.json` (`TECH-CF027F3CF3908493`)
**Source validation:** `imported`

## When to use

- TryHackMe | Snyk Open Source | Write-Up
- web

## Steps

### 1. Introduction

### Let’s start by meeting Jessica! Answer: _none_ * * *

**Expected:** Section objective confirmed.

### 2. Meet Jessica

### Ready? Let’s get going! Answer: _none_ * * *

**Expected:** Section objective confirmed.

### 3. Understanding Open Source Security Risks

### Which JSON-formatted manifest file serves as the central hub for Node.js projects, listing metadata, scripts, and dependency declarations? Answer: `package.json` ### How many dependencies do we have for this new feature? Answer: `5` ### Which term describes indirect package dependencies formed through shared prerequisites, possibly concealing vulnerabilities and demanding cautious assessment? Answer: `transitive dependencies` * * *

**Expected:** Section objective confirmed.

### 4. Getting Started with Snyk Open Source

### What single authentication mechanism allows users to transition smoothly amongst various linked platforms and services? Answer: `Single Sign-On` * * *

**Expected:** Section objective confirmed.

### 5. Diving Deeper Into Vulnerabilities

### What is the version of the vulnerable lodash package? Answer: `2.4.2` ### Which vulnerability allows an attacker to modify an Object? Answer: `prototype pollution` * * *

**Expected:** Section objective confirmed.

### 6. Remediating Vulnerabilities

### What does CVSS stand for? Answer: `Common Vulnerability Scoring System` ### Should the development team bulk fix all the vulnerabilities found in this new feature? (y/n) Answer: `n` * * *

**Expected:** Section objective confirmed.

### 7. Automating the Process Through CI/CD Pipelines

### How does CircleCI help streamline pipeline configuration and standardisation? Answer: `Orb` ### What file defines the GitHub Actions workflow configuration that enables automation and customised sequences for building, testing, and deploying? Answer: `YAML` * * *

**Expected:** Section objective confirmed.

### 8. Implementing Continuous Monitoring

### Which collaborative DevOps practice combines real-time communication channels, automation, and operational agility? Answer: `ChatOps` * * *

**Expected:** Section objective confirmed.

### 9. Establishing Best Practices

### Well done Jessica, she did it! Answer: _none_ * * * That concludes this room. I haven’t used Snyk before, and even if I never will professionally, I think it is still very useful to know what it can do! [Uncategorized](https://blog.michweb.de/category/uncategorized/) | Tags: [TryHackMe](https://blog.michweb.de/tag/tryhackme/)

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
