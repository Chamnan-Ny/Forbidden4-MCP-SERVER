---
id: challenge-tryhackme-slingshot-write-up-62bfe1
name: TryHackMe | Slingshot | Write-Up
description: > Source: https://blog.michweb.de/2024/01/28/tryhackme-slingshot-write-up/ January 28, 2024 The Slingshot room hosted by TryHackMe challenges to retrace an attacker’s steps after they enumerate and compromise a web server. More details can be found here: <https://tryhackme.com/room/slingshot> * * * Table of Contents Toggle
category: web
triggers: [tryhackme slingshot write-up, web, tryhackme, slingshot, write-up]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-91eddb3859de
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe | Slingshot | Write-Up

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-91eddb3859de.json` (`TECH-09F31F621B319232`)
**Source validation:** `imported`

## When to use

- TryHackMe | Slingshot | Write-Up
- web

## Steps

### 1. Scenario

> Slingway Inc., a leading toy company, has recently noticed suspicious activity on its e-commerce web server and potential modifications to its database. To investigate the suspicious activity, they’ve hired you as a SOC Analyst to look into the web server logs and uncover any instances of malicious activity. > > To aid in your investigation, you’ve received an Elastic Stack instance containing logs from the suspected attack. Below, you’ll find credentials to access the Kibana dashboard. Slingway’s IT staff mentioned that the suspicious activity started on **July 26, 2023**. > > By investigating and answering the questions below, we can create a timeline of events to lead the incident respo

**Expected:** Section objective confirmed.

### 2. Questions

### What was the attacker’s IP? Assuming the attacker did some automated scans on the system, the IP address should be accountable for many activities. So I opened the field `transaction.remote_address` to see a list of all remote addresses and their relative number of activities to see which IP address had the most activity. Opening the field transaction.remote_address to find the attacker’s IP address Answer: `10.0.2.15` * * * ### What was the first scanner that the attacker ran against the web server? I assumed the first scanner should be an Nmap scan as usual, but regardless, I filtered for the attacker’s IP address and sorted all activities by date, starting with the oldest to find the

**Expected:** Section objective confirmed.

### 3. Conclusion

> After completing the log investigation, you can present confident findings that an attacker compromised the web server and database. You managed to follow the timeline of events, allowing for a clearer understanding of the incident and actions performed. > > In response to this incident, Slingway Inc. should address the identified vulnerabilities promptly to enhance the security of its web server. Furthermore, the company should take appropriate steps to notify affected customers about the data breach and implement proactive security measures to mitigate future attacks. > > Your investigation’s comprehensive findings and actionable insights will enable Slingway Inc. to mitigate the damage

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
