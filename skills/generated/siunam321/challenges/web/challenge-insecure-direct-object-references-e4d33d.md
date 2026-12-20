---
id: challenge-insecure-direct-object-references-e4d33d
name: Insecure direct object references
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Insecure direct object references! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [insecure direct object references, idor, unknown, insecure, direct, object, references]
tools: [burpsuite, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-c2818095034c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Insecure direct object references

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-c2818095034c.json` (`TECH-C01B719935F13EBE`)
**Source validation:** `imported`

## When to use

- Insecure direct object references
- idor
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can see there is a Live chat link: Hmm... Let's send something and intercept the request in Burp Suite: Nothing weird. How about the View transcript button? It's sending a POST request to /download-transcript with the transcript data. Let's forward that request. Then, we'll see this request, which is very interesting: It's sending a GET request to /download-transcript/4.txt! Hmm... What if I change the 4.txt to 1.txt? Or 2.txt, and so on? To do so, I'll send that GET reque

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
