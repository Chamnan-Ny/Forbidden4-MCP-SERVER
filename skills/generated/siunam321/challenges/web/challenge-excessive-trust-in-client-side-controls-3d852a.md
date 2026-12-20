---
id: challenge-excessive-trust-in-client-side-controls-3d852a
name: Excessive trust in client-side controls
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Excessive trust in client-side controls! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [excessive trust in client-side controls, csrf, unknown, excessive, trust, client-side, controls]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-e3f850d87827
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Excessive trust in client-side controls

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-e3f850d87827.json` (`TECH-AA8D1D02DF7429FF`)
**Source validation:** `imported`

## When to use

- Excessive trust in client-side controls
- csrf
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: Let's go to the /cart page: As you can see, we only have $100 store credit. In the lab background, we need to buy the product Lightweight l33t leather jacket: Let's click view detail: Now, we can click the Add to cart button, and intercept the request via Burp Suite: When we clicked that button, it'll send a POST request to /cart with parameter: productId=1, redir=PRODUCT, quantity=1, and price=133700. Let's forward that request, and go to /cart page: In here, we

**Expected:** we see that the product has been added to our cart.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
