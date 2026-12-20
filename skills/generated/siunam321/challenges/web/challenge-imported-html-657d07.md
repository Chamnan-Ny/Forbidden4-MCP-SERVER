---
id: challenge-imported-html-657d07
name: Imported HTML (a69614)
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS using web messages and a JavaScript URL! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [imported html, xss, unknown, imported, html]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-3935cc6a7daf
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-3935cc6a7daf.json` (`TECH-2CEE2E76F867D3E4`)
**Source validation:** `imported`

## When to use

- Imported HTML
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: View source page: In this web message, it's vulnerable to DOM-based XSS, as it doesn't verify the origin of incoming messages correctly in the event listener, properties and functions that are called by the event listener. Also, we can also see a sink (Dangerous function): innerHTML. It allows us to write HTML code to the element. Armed with above information, we can host a malicious HTML file that contains Documented artifact: As the event listener does not verify the origin of the message, and the `postMessage()` method specifies the `targetOrigin` `"*"`, the event listener accepts the payload and passes it into the `innerHTML` sink. Let's go to the exploit server to host the payload, and test it: It worked! Let's deliver the payload to victim: # What we've learned: 1. DOM XSS using web messages

**Expected:** [...] Ads to be inserted here [...]

### 2. Exploitation

Home page: View source page: In this web message, it's vulnerable to DOM-based XSS, as it doesn't verify the origin of incoming messages correctly in the event listener, properties and functions that are called by the event listener. Also, we can see a sink (Dangerous function): location.href. It allows us to redirect to a page. But before it do that, it checks the message data contains http: or https:. Armed with above information, we can host a malicious HTML file that contains

### 3. Exploitation (command 2)

Home page: View source page: In this web message, it's vulnerable to DOM-based XSS, as it doesn't verify the origin of incoming messages correctly in the event listener, properties and functions that are called by the event listener. Also, we can see a sink (Dangerous function): location.href. It allows us to redirect to a page. But before it do that, it checks the message data contains http: or https:. Armed with above information, we can host a malicious HTML file that contains Documented artifact: As the event listener does not verify the origin of the message, and the `postMessage()` method specifies the `targetOrigin` `"*"`, the event listener accepts the payload and passes it into the `location.href` sink. The `postMessage()` method payload is to set the `location.href` sink to `javascript:print()`, and the `//` is to comment out the rest of the JavaScript code. Then, the `https:` is to pass the `indexOf()` check. Let's host it on the exploit server, and test it: It worked! Let's

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
