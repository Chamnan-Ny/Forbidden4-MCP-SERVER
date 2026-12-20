---
id: challenge-dom-xss-in-document-write-sink-using-source-location-search-inside-a-select-element-53c62f
name: DOM XSS in document.write sink using source location.search inside a select element
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in document.write sink using source location.search inside a select element! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [dom xss in document.write sink using source location.search , xss, unknown, dom, document.write, sink, source, location.search, inside, select]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-cd5f4b142428
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DOM XSS in document.write sink using source location.search inside a select element

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-cd5f4b142428.json` (`TECH-DB24CFB8FD5FF191`)
**Source validation:** `imported`

## When to use

- DOM XSS in document.write sink using source location.search inside a select element
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: Let's view the of those products: In here, we can see there is a Check stock button. Let's click on it and intercept the request via Burp Suite: When we clicked that button, it'll send a POST request to /product/stock, with parameter productId and storeId. View source page: Let's look at the form's JavaScript codes: store = our URL GET parameter storeId If store is set, then use document.write sink to write tag with storeId Since we have control of storeId GET parameter, we can try to Documented artifact: var stores = ["London","Paris","Milan"]; var store = (new URLSearchParams(window.location.search)).get('storeId'); document.write(''); if(store) { document.write(''+store+''); } for(var i=0;i'+stores[i]+''); } document.write(''); Check stock

### 2. Exploitation (command 2)

Home page: Let's view the of those products: In here, we can see there is a Check stock button. Let's click on it and intercept the request via Burp Suite: When we clicked that button, it'll send a POST request to /product/stock, with parameter productId and storeId. View source page: Let's look at the form's JavaScript codes: store = our URL GET parameter storeId If store is set, then use document.write sink to write tag with storeId Since we have control of storeId GET parameter, we can try to Documented artifact: alert(document.domain)

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
