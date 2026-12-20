---
id: challenge-idor-4f38c3
name: IDOR
description: In this room, you're going to learn what an IDOR vulnerability is, what they look like, how to find them and a practical task exploiting a real case scenario. What is an IDOR? IDOR stands for Insecure Direct Object Reference and is a type of access control vulnerability. This type of vulnerability can occur when a web server receives user-supplied input to retrieve objects (files, data, documents), too much trust has been placed on the input data, and it is not validated on the server-side to confirm the requested object belongs to the user requesting it. What does IDOR stand for? *Insecure Di
category: web
triggers: [idor, unknown]
tools: [strings, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-63c016d1e859
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# IDOR

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-63c016d1e859.json` (`TECH-9C5A3137550A8C7C`)
**Source validation:** `imported`

## When to use

- IDOR
- Unknown

## Steps

### 1. An IDOR Example

Imagine you've just signed up for an online service, and you want to change your profile information. The link you click on goes to http://online-service.thm/profile?user_id=1305, and you can see your information. Curiosity gets the better of you, and you try changing the user_id value to 1000 instead (http://online-service.thm/profile?user_id=1000), and to your surprise, you can now see another user's information. You've now discovered an IDOR vulnerability! Ideally, there should be a check on Documented artifact: Changing the order ID from 1234 to 1000 has displayed another user's invoice, confirming an IDOR vulnerability on the website. <REDACTED_FLAG> https://onlinestore.thm/order/1000/invoice

### 2. A Practical IDOR Example

Begin by pressing the Start Machine button; once started, click the below link and open it in a new browser tab: https://10-10-92-241.p.thmlabs.com Firstly you'll need to log in. To do this, click on the customer's section and create an account. Once logged in, click on the Your Account tab. The Your Account section gives you the ability to change your information such as username, email address and password. You'll notice the username and email fields pre-filled in with your information. We'll Documented artifact: https://10-10-92-241.p.thmlabs.com/api/v1/customer?id=3

**Expected:** returns in JSON format your user id, username and email address.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
