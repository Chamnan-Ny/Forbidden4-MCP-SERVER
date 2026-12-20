---
id: challenge-insufficient-workflow-validation-f39cfa
name: Insufficient workflow validation
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Insufficient workflow validation! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [insufficient workflow validation, csrf, unknown, insufficient, workflow, validation]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-d21e3db47ea0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Insufficient workflow validation

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-d21e3db47ea0.json` (`TECH-F26D4917EF5DD605`)
**Source validation:** `imported`

## When to use

- Insufficient workflow validation
- csrf
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: Now, we can try to buy the Lightweight l33t leather jacket: When we clicked the Add to cart button, it'll send a POST request to /cart, with parameter productId=1, redir=PRODUCT and quantity. Then, we can go to /cart page: As you can see, we have added that product to our cart. Let's try to click the Place order button: When we clicked that button, it'll send a POST request to /cart/checkout, with parameter csrf. Let's forward that request: When we don't have eno

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
