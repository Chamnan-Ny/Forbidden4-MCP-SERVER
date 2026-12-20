---
id: challenge-red-panda-search-made-with-spring-boot-10c541
name: Red Panda Search | Made with Spring Boot
description: Public write-up for Red Panda Search | Made with Spring Boot.
category: web
triggers: [red panda search made with spring boot, sql_injection, unknown, red, panda, search, made, spring, boot]
tools: [wget, socat, python, strings, file, exiftool, tcpdump]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-78b6cbfcb1cf
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Red Panda Search | Made with Spring Boot

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-78b6cbfcb1cf.json` (`TECH-3440B2248F90588D`)
**Source validation:** `imported`

## When to use

- Red Panda Search | Made with Spring Boot
- sql_injection
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** The `author` GET parameter may vulnerable to Local File Inclusion (LFI)?

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: Nope. Okay, let's take a step back. Maybe there is a command injection in `/search`?? **Input:**

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** **Output:**

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Ohh... There must be a filter filtering special characters. Let's test them all one by one. **Banned:**

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** **Allowed:**

### 6. Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** I'll write a simple python script to test the command injection:

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
