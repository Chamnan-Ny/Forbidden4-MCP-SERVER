---
id: challenge-ssrf-with-blacklist-based-input-filter-3688d9
name: SSRF with blacklist-based input filter
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SSRF with blacklist-based input filter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [ssrf with blacklist-based input filter, ssrf, unknown, blacklist-based, input, filter]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-3e2928b0364f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SSRF with blacklist-based input filter

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-3e2928b0364f.json` (`TECH-44D5759CEE7CDFB1`)
**Source validation:** `imported`

## When to use

- SSRF with blacklist-based input filter
- ssrf
- Unknown

## Steps

### 1. Exploitation

Home page: In the previous labs, we found that the stock check feature has a Server-Side Request Forgery(SSRF) vulnerability: We clicked the Check stock button, it'll send a POST request to /product/stock, with parameter stockApi, and it's value is interesting: URL decoded: Now, what if I change the domain to localhost? It gets blocked. How about 127.0.0.1? Same. To bypass this filter, we can use refer to HackTricks: Let's use 127.1: Hmm... Still getting blocked. Maybe the application is checkin Documented artifact: http://stock.weliketoshop.net:8080/product/stock/check?productId=1&storeId=1

### 2. Exploitation

Home page: In the previous labs, we found that the stock check feature is vulnerable to Server-Side Request Forgery(SSRF). When we clicked the Check stock button, it'll send a POST request to /product/stock, with parameter stockApi, and it's value is interesting. URL decoded: Now, what if I change the domain to localhost? Hmm... The host must be stock.weliketoshop.net. To bypass that, we can use @: The application didn't block us. Next, we can use the # to create an HTML anchor: However, this ti Documented artifact: http://stock.weliketoshop.net:8080/product/stock/check?productId=1&storeId=1

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
