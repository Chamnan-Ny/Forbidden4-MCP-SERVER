---
id: challenge-basic-ssrf-against-the-local-server-8b9540
name: Basic SSRF against the local server
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Basic SSRF against the local server! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [basic ssrf against the local server, ssrf, unknown, basic, local, server]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-f91659c49b6c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Basic SSRF against the local server

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-f91659c49b6c.json` (`TECH-82B0BECE2101B22F`)
**Source validation:** `imported`

## When to use

- Basic SSRF against the local server
- ssrf
- Unknown

## Steps

### 1. Exploitation

Home page: Let's view one of those products detail: In here, we can see that users are allowed to check the stock. Let's click the Check stock button, and intercept the request via Burp Suite: When we clicked the Check stock button, it'll send a POST request to /product/stock, with parameter stockApi and it's value is interesting: URL decoded: As you can see, it's sending a request to an internal API. What if I change the domain to localhost, and forward the request? Oh! It displays the home pag Documented artifact: http://stock.weliketoshop.net:8080/product/stock/check?productId=1&storeId=1

### 2. Exploitation (command 2)

Home page: Let's view one of those products detail: In here, we can see that users are allowed to check the stock. Let's click the Check stock button, and intercept the request via Burp Suite: When we clicked the Check stock button, it'll send a POST request to /product/stock, with parameter stockApi and it's value is interesting: URL decoded: As you can see, it's sending a request to an internal API. What if I change the domain to localhost, and forward the request? Oh! It displays the home pag Documented artifact: http://localhost/admin/delete?username=carlos

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
