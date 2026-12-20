---
id: challenge-information-disclosure-in-error-messages-3162ac
name: Information disclosure in error messages
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Information disclosure in error messages! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [information disclosure in error messages, general, unknown, information, disclosure, error, messages]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-92397ade8d14
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Information disclosure in error messages

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-92397ade8d14.json` (`TECH-634D3889A0BD2797`)
**Source validation:** `imported`

## When to use

- Information disclosure in error messages
- general
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can view the details of each products. Let's click on the View details button: In here, we can see there is a GET parameter called productId. Hmm... What if that parameter is doing a SQL query? If so, we can try to trigger a SQL error via ': Boom! We found it! Web application version: Apache Struts 2 2.3.31 In searchsploit(An offline version of Exploit-DB), we can see that it's vulnerable to Remote Code Execution(RCE)! Documented artifact: ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Information-Disclosure/ID-1] └─# searchsploit Apache Struts 2 2.3.31 -------------------------------------------------------------------------------------------------------- --------------------------------- Exploit Title | Path -------------------------------------------------------------------------------------------------------- --------------------------------- Apache Struts 2.0.1 < 2.3.33 / 2.5 < 2.5.10 - Arbitrary Code Execution | multiple/remote/44556.py Apache Struts 2.3 < 2.3.34

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
