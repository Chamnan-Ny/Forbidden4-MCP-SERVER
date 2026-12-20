---
id: challenge-server-side-pause-based-request-smuggling-87c47b
name: Server-side pause-based request smuggling
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Server-side pause-based request smuggling! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆
category: web
triggers: [server-side pause-based request smuggling, csrf, unknown, server-side, pause-based, request, smuggling]
tools: [burpsuite, python, strings]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-97c61ed2b053
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Server-side pause-based request smuggling

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-97c61ed2b053.json` (`TECH-E79179DE2D420DA8`)
**Source validation:** `imported`

## When to use

- Server-side pause-based request smuggling
- csrf
- Unknown

## Steps

### 1. Server-side pause-based desync

You can potentially use the pause-based technique to elicit CL.0-like behavior, allowing you to construct server-side request smuggling exploits for websites that may initially appear secure. This is dependent on the following conditions: The front-end server must immediately forward each byte of the request to the back-end rather than waiting until it has received the full request. The front-end server must not (or can be encouraged not to) time out requests before the back-end server. The back Documented artifact: POST /example HTTP/1.1 Host: vulnerable-website.com Connection: keep-alive Content-Type: application/x-www-form-urlencoded Content-Length: 34 GET /hopefully404 HTTP/1.1 Foo: x

### 2. Testing for pause-based CL.0 vulnerabilities

It's possible to test for pause-based CL.0 vulnerabilities using Burp Repeater, but only if the front-end server forwards the back-end's post-timeout response to you the moment it's generated, which isn't always the case. To test it, we can use the Turbo Intruder extension as it lets you pause mid-request then resume regardless of whether you've received a response. In Burp Repeater, create a CL.0 request smuggling probe like we used in the example above, then send it to Turbo Intruder: In Turbo Documented artifact: POST /example HTTP/1.1 Host: vulnerable-website.com Connection: keep-alive Content-Type: application/x-www-form-urlencoded Content-Length: 34 GET /hopefully404 HTTP/1.1 Foo: x

### 3. Testing for pause-based CL.0 vulnerabilities (command 2)

It's possible to test for pause-based CL.0 vulnerabilities using Burp Repeater, but only if the front-end server forwards the back-end's post-timeout response to you the moment it's generated, which isn't always the case. To test it, we can use the Turbo Intruder extension as it lets you pause mid-request then resume regardless of whether you've received a response. In Burp Repeater, create a CL.0 request smuggling probe like we used in the example above, then send it to Turbo Intruder: In Turbo

```python
concurrentConnections=1
requestsPerConnection=100
pipeline=False
```

### 4. Testing for pause-based CL.0 vulnerabilities (command 3)

It's possible to test for pause-based CL.0 vulnerabilities using Burp Repeater, but only if the front-end server forwards the back-end's post-timeout response to you the moment it's generated, which isn't always the case. To test it, we can use the Turbo Intruder extension as it lets you pause mid-request then resume regardless of whether you've received a response. In Burp Repeater, create a CL.0 request smuggling probe like we used in the example above, then send it to Turbo Intruder: In Turbo

```python
engine.queue(target.req, pauseMarker=['\r\n\r\n'], pauseTime=60000)
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
