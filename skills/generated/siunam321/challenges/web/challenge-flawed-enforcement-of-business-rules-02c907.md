---
id: challenge-flawed-enforcement-of-business-rules-02c907
name: Flawed enforcement of business rules
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Flawed enforcement of business rules! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [flawed enforcement of business rules, general, unknown, flawed, enforcement, business, rules]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-c43a4ac141c6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Flawed enforcement of business rules

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-c43a4ac141c6.json` (`TECH-D33E86D82BE2EB74`)
**Source validation:** `imported`

## When to use

- Flawed enforcement of business rules
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: In here, we can see that there is a code: NEWCUST5. Let's try to buy the leather jacket: Then go to /cart page: Now, let's try to apply the NEWCUST5 coupon: Now the total price is reduced by 5 dollars! Hmm... What if we can apply infinite amount of that coupon?? Well, we can't do that. Let's remove that item from our cart. After poking around the web site, I found that there is a newsletter subscription: Let's try to sign up! We have 1 more coupon! SIGNUP30 Hmm..

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
