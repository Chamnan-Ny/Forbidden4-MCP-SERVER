---
id: challenge-server-side-template-injection-in-a-sandboxed-environment-afb9d6
name: Server-side template injection in a sandboxed environment
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Server-side template injection in a sandboxed environment! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆
category: web
triggers: [server-side template injection in a sandboxed environment, general, unknown, server-side, template, injection, sandboxed, environment]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8c095d748748
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Server-side template injection in a sandboxed environment

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8c095d748748.json` (`TECH-E4AE8E62EF4E2D55`)
**Source validation:** `imported`

## When to use

- Server-side template injection in a sandboxed environment
- general
- Unknown

## Steps

### 1. Exploitation

Login as user content-manager: In previous labs, we found that we can edit product posts' template: Let's clean that up: Next, we need to know which template engine is using via triggering an error: It's using a template engine called FreeMarker, which is written in Java. Then, we can try to get code execution: Hmm... Instantiating freemarker.template.utility.Execute is not allowed in the template for security reasons. Looks like we're inside a sandbox, which will have a hard time to get code ex

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
