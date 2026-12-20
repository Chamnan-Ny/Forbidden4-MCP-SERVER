---
id: challenge-cyber-kill-chain-b1b626
name: Cyber Kill Chain
description: In this exercise, we will investigate a cyber attack in which the attacker defaced an organization's website. This organization has Splunk as a SIEM solution setup. Our task as a Security Analysis would be to investigate this cyber attack and map the attacker's activities into all 7 of the Cyber Kill Chain Phases. It is important to note that we don't need to follow the sequence of the cyber kill chain during the Investigation. One finding in one phase will lead to another finding that may have mapped into some other phase.
category: web
triggers: [cyber kill chain, sql_injection, unknown, cyber, kill, chain]
tools: [python, strings, file, whois, dig]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-faad8fe83de3
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Cyber Kill Chain

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-faad8fe83de3.json` (`TECH-909B3B8C378F34BB`)
**Source validation:** `imported`

## When to use

- Cyber Kill Chain
- sql_injection
- Unknown

## Steps

### 1. Reconnaissance Phase

Reconnaissance Phase Reconnaissance is an attempt to discover and collect information about a target. It could be knowledge about the system in use, the web application, employees or location, etc. We will start our analysis by examining any reconnaissance attempt against the webserver imreallynotbatman.com. From an analyst perspective, where do we first need to look? If we look at the available log sources, we will find some log sources covering the network traffic, which means all the inbound

### 2. Exploitation Phase

Exploitation Phase The attacker needs to exploit the vulnerability to gain access to the system/server. In this task, we will look at the potential exploitation attempt from the attacker against our web server and see if the attacker got successful in exploiting or not. To begin our investigation, let's note the information we have so far: We found two IP addresses from the reconnaissance phase with sending requests to our server. One of the IPs {target_ip} was seen attempting to scan the serve

**Expected:** show the result.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
