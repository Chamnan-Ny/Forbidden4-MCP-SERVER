---
id: challenge-0-search-results-for-alert-document-domain-42395f
name: 0 search results for 'alert(document.domain)'
description: Public write-up for 0 search results for 'alert(document.domain)'.
category: web
triggers: [0 search results for alert document.domain, xss, unknown, search, results, alert, document.domain]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-92364d1ad949
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# 0 search results for 'alert(document.domain)'

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-92364d1ad949.json` (`TECH-462DFADE0AA97D4A`)
**Source validation:** `imported`

## When to use

- 0 search results for 'alert(document.domain)'
- xss
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: In here, we see the **AngularJS JavaScript library is being used, and the ` ` tag is in `ng-app` directive.** **Let's try to inject some JavaScript code:**

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** **View source page:**

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: As you can see, the `<>` is HTML encoded. **However, since AngularJS is being used, we can execute JavaScript expressions within double curly braces:** (From [PayloadAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/XSS%20Injection/XSS%20in%20Angular.md#storedreflected-xss---simple-alert-in-angularjs))

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: We did it! # What we've learned: 1. DOM XSS in AngularJS expression with angle brackets and double quotes HTML-encoded

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
