---
id: challenge-intro-to-endpoint-security-ca9092
name: Intro to Endpoint Security
description: In this room, we will introduce the fundamentals of endpoint security monitoring, essential tools, and high-level methodology. This room gives an overview of determining a malicious activity from an endpoint and mapping its related events. To start with, we will tackle the following topics to build a stepping stone on how to deal with Endpoint Security Monitoring. Endpoint Security Fundamentals Endpoint Logging and Monitoring Endpoint Log Analysis At the end of this room, we will have a threat simulation wherein you need to investigate and remediate the infected machines. This activity may req
category: misc
triggers: [intro to endpoint security, networking, unknown, intro, endpoint, security]
tools: [file, wireshark]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-cff090943c5f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Intro to Endpoint Security

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-cff090943c5f.json` (`TECH-838E03EA9893A1BD`)
**Source validation:** `imported`

## When to use

- Intro to Endpoint Security
- networking
- Unknown

## Steps

### 1. Endpoint Logging and Monitoring

From the previous task, we have learned basic knowledge about the Windows Operating system﻿ in terms of baseline processes and essential tools to analyze events and artefacts running on the machine. However, this only limits us from observing real-time events. With this, we will introduce the importance of endpoint logging, which enables us to audit significant events across different endpoints, collect and aggregate them for searching capabilities, and better automate the detection of anomalies Documented artifact: C:\Users\Administrator\> osqueryi Using a virtual database. Need help, type 'help' osquery>

**Expected:** shown below.

### 2. Endpoint Logging and Monitoring (command 2)

From the previous task, we have learned basic knowledge about the Windows Operating system﻿ in terms of baseline processes and essential tools to analyze events and artefacts running on the machine. However, this only limits us from observing real-time events. With this, we will introduce the importance of endpoint logging, which enables us to audit significant events across different endpoints, collect and aggregate them for searching capabilities, and better automate the detection of anomalies Documented artifact: osquery> select pid,name,path from processes where name='lsass.exe'; +-----+-----------+-------------------------------+ | pid | name | path | +-----+-----------+-------------------------------+ | 748 | lsass.exe | C:\Windows\System32\lsass.exe | +-----+-----------+-------------------------------+ osquery>

**Expected:** shown below.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
