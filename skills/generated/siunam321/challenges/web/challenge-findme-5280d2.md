---
id: challenge-findme-5280d2
name: findme
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [findme, general, picoctf]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-b21af3796f1f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# findme

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-b21af3796f1f.json` (`TECH-D6B209178C06BD97`)
**Source validation:** `imported`

## When to use

- findme
- general
- picoCTF

## Steps

### 1. Enumeration

Home page: In here, we see there's a login page! Let's try test:test: Nope. We need to try test:test!: Now, what I would like to do is fire up Burp Suite, and proxying ALL the HTTP traffics. Burp Suite HTTP history: When we click the "test" button, it'll send a POST request to /login, with parameter username and password. If we're authenticated, it'll redirect us to */next-page/id=cGljb0NURntwcm94aWVzX2Fs*. /next-page/id=cGljb0NURntwcm94aWVzX2Fs: In this page, it has a JavaScript code: After 2 s

```bash
setTimeout(function () {
   // after 2 seconds
   window.location = "/next-page/id=bF90aGVfd2F5X2UzMWJiNzZkfQ==";
}, 0.5)
```

**Expected:** we see there's a login page! Let's try test:test: Nope.

### 2. Enumeration (command 2)

Home page: In here, we see there's a login page! Let's try test:test: Nope. We need to try test:test!: Now, what I would like to do is fire up Burp Suite, and proxying ALL the HTTP traffics. Burp Suite HTTP history: When we click the "test" button, it'll send a POST request to /login, with parameter username and password. If we're authenticated, it'll redirect us to */next-page/id=cGljb0NURntwcm94aWVzX2Fs*. /next-page/id=cGljb0NURntwcm94aWVzX2Fs: In this page, it has a JavaScript code: After 2 s Documented artifact: cGljb0NURntwcm94aWVzX2FsbF90aGVfd2F5X2UzMWJiNzZkfQ==

**Expected:** we see there's a login page! Let's try test:test: Nope.

### 3. Enumeration (command 3)

Home page: In here, we see there's a login page! Let's try test:test: Nope. We need to try test:test!: Now, what I would like to do is fire up Burp Suite, and proxying ALL the HTTP traffics. Burp Suite HTTP history: When we click the "test" button, it'll send a POST request to /login, with parameter username and password. If we're authenticated, it'll redirect us to */next-page/id=cGljb0NURntwcm94aWVzX2Fs*. /next-page/id=cGljb0NURntwcm94aWVzX2Fs: In this page, it has a JavaScript code: After 2 s

```bash
┌[siunam♥earth]-(~/ctf/picoCTF-2023)-[2023.03.15|19:57:49(HKT)]
└> echo 'cGljb0NURntwcm94aWVzX2FsbF90aGVfd2F5X2UzMWJiNzZkfQ==' | base64 -d
<REDACTED_FLAG>
```

**Expected:** we see there's a login page! Let's try test:test: Nope.

## Placeholders to review

`HKT`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
