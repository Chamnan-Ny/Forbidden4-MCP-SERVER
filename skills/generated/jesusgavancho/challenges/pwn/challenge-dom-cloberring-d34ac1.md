---
id: challenge-dom-cloberring-d34ac1
name: dom cloberring
description: If the website adds the JavaScript code into the DOM when loading page as below, We may manipulate this someObj and override the properties (url here) using anchor elements, then we can execute arbitrary JavaScript code. For example, insert the following code in the comment, search, etc. in the target website.
category: pwn
triggers: [dom cloberring, general, unknown, dom, cloberring]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-edc7513a3dc2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# dom cloberring

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-edc7513a3dc2.json` (`TECH-F1DA5EA320CE1D0E`)
**Source validation:** `imported`

## When to use

- dom cloberring
- general
- Unknown

## Steps

### 1. Basic Exploitation

If the website adds the JavaScript code into the DOM when loading page as below, We may manipulate this someObj and override the properties (url here) using anchor elements, then we can execute arbitrary JavaScript code. For example, insert the following code in the comment, search, etc. in the target website. Documented artifact: window.onload = function() { let someObj = window.someObj || {}; let script = document.createElement('script'); script.src = someObj.url; document.body.appendChild(script); }

### 2. Basic Exploitation (command 2)

If the website adds the JavaScript code into the DOM when loading page as below, We may manipulate this someObj and override the properties (url here) using anchor elements, then we can execute arbitrary JavaScript code. For example, insert the following code in the comment, search, etc. in the target website. Documented artifact:

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
