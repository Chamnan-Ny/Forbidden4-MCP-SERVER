---
id: challenge-burp-suite-intruder-17adf8
name: Burp Suite Intruder
description: In the previous task, we gained access to the support system. Now it's time to see what we can do with it! The home interface shows us a table of tickets -- if we click on any of the rows in the table, we get redirected to a page where we can view the full ticket. Looking at the URL, we can see that these pages are numbered, e.g.: http://{target_ip}/support/ticket/NUMBER So, what does this mean? The numbering means that we know the tickets aren't being identified by hard-to-guess IDs -- they are simply assigned an integer identifier. What happens if we use intruder to fuzz the/support/ticket/N
category: web
triggers: [burp suite intruder, sql_injection, unknown, burp, suite, intruder]
tools: [ffuf, burpsuite, wget, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-1375216feea0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Burp Suite Intruder

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-1375216feea0.json` (`TECH-4CBA6783BA79FCE4`)
**Source validation:** `imported`

## When to use

- Burp Suite Intruder
- sql_injection
- Unknown

## Steps

### 1. Example

We have covered a lot of theory in the last section -- it is now past time that we put it all into practice. Let's try to gain access to the support portal: /support/login. This is a fairly typical login portal. Looking at the source code for the form, we can see that there are no protective measures in place: Support Login Form Source Code This lack of protective measures means that we could very easily attack this form using a cluster bomb attack for a bruteforce. But, there is a much easier o Documented artifact: Username Password Login!

### 2. CSRF Token Bypass

Let's crank this up a notch with an extra mile exercise. This challenge will be a slightly harder variant of the credential stuffing attack that we carried out a few tasks ago -- only this time there will be measures in place to make bruteforcing harder. If you are comfortable using Burp Macros, please feel free to do this challenge blind; otherwise, read on! Let's start by catching a request to http://{target_ip}/admin/login/ and reviewing the response: Example Positions HTTP/1.1 200 OK Server Documented artifact: Username Password Login!

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
