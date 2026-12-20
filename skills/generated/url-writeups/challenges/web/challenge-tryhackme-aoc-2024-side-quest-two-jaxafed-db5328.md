---
id: challenge-tryhackme-aoc-2024-side-quest-two-jaxafed-db5328
name: TryHackMe: AoC 2024 Side Quest Two | jaxafed
description: > Source: https://jaxafed.github.io/posts/tryhackme-aoc2024_sidequest_two/ TryHackMe: AoC 2024 Side Quest Two TryHackMe: AoC 2024 Side Quest Two **Second Side Quest** started with exploiting an **XML External Entity (XXE)** vulnerability to perform a **Server-Side Request Forgery (SSRF)** attack on the machine associated with **Advent of Cyber Day 5**. This allowed us to reach an internal server and discover the endpoint for the keycard. After obtaining the keycard and discovering the password stored on it, we used it to disable the firewall on the servers and used the credentials provided in 
category: web
triggers: [tryhackme aoc 2024 side quest two jaxafed, tryhackme, web, aoc, side, quest, two, jaxafed]
tools: [nc]
artifacts: [.webp]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-5dcb44367c7e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe: AoC 2024 Side Quest Two | jaxafed

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-5dcb44367c7e.json` (`TECH-E4C4A7DBCCEF79B3`)
**Source validation:** `imported`

## When to use

- TryHackMe: AoC 2024 Side Quest Two | jaxafed
- TryHackMe
- web

## Steps

### 1. Finding the Keycard __

### SSRF via XXE __ To solve the`Advent of Cyber Day 5` challenge, we exploited an **XXE** vulnerability to read files from the system using the payload provided in the room: __ ` 1 2 3 4 5 6 7 8 | <!--?xml version="1.0" ?--> <!DOCTYPE foo [<!ENTITY payload SYSTEM "/etc/hosts"> ]> <wishlist> <user_id>1</user_id> <item> <product_id>&payload;</product_id> </item> </wishlist> ---|--- ` This payload works and allows us to read files from the system. [](/images/tryhackme_aoc2024_sidequest_two/web_80_xxe.webp) However, beyond reading files, we can attempt to exploit the **XXE** vulnerability to achieve **SSRF** by supplying a **URL** instead of a **file path** in the entity. The modified payload l

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Side Quest __

With the password from the keycard in hand, we can proceed to the side quest, which involves two machines:**Yin** and **Yang**. ### Disabling the Firewall __ Initial scans of the machines reveal that the only open port on both machines is`21337`, which hosts an **HTTP** server. Visiting port `21337` on both servers, we encounter the same web application prompting us for a decryption key to unlock the server. [](/images/tryhackme_aoc2024_sidequest_two/web_21337_index.webp) Submitting the password obtained from the keycard results in a confirmation message stating that the password is correct and the server is unlocked. [](/images/tryhackme_aoc2024_sidequest_two/web_21337_unlock.webp) After un

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
