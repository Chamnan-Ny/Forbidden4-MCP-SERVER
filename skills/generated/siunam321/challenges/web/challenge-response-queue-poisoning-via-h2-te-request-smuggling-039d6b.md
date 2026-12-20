---
id: challenge-response-queue-poisoning-via-h2-te-request-smuggling-039d6b
name: Response queue poisoning via H2.TE request smuggling
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: HTTP request smuggling, confirming a CL.TE vulnerability via differential responses! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [response queue poisoning via h2.te request smuggling, general, unknown, response, queue, poisoning, h2.te, request, smuggling]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-7fce6d93f207
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Response queue poisoning via H2.TE request smuggling

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-7fce6d93f207.json` (`TECH-D809DC31F01E2E5B`)
**Source validation:** `imported`

## When to use

- Response queue poisoning via H2.TE request smuggling
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Burp Suite HTTP history: Let's send that request to Burp Suite's Repeater, and test HTTP request smuggling: Then change the request method to POST: First, we'll test CL.TE (Front-end uses Content-Length header, back-end uses Transfer-Encoding header) HTTP request smuggling. Send an attack request: Send a normal request: Nope. It doesn't work. Next, we'll test TE.CL (Front-end uses Transfer-Encoding header, back-end uses Content-Length header) HTTP request smuggling. Send an attack req Documented artifact: POST / HTTP/1.1 Host: 0a38005e0453f16bc058355500550074.web-security-academy.net Content-Type: application/x-www-form-urlencoded Content-Length: 35 Transfer-Encoding : chunked 0 GET /404pls HTTP/1.1 X-Foo: x

**Expected:** returns a 404 response: Now, we can confirm that the web application is vulnerable to H2.

### 2. Exploitation (command 2)

Home page: Burp Suite HTTP history: Let's send that request to Burp Suite's Repeater, and test HTTP request smuggling: Then change the request method to POST: First, we'll test CL.TE (Front-end uses Content-Length header, back-end uses Transfer-Encoding header) HTTP request smuggling. Send an attack request: Send a normal request: Nope. It doesn't work. Next, we'll test TE.CL (Front-end uses Transfer-Encoding header, back-end uses Content-Length header) HTTP request smuggling. Send an attack req Documented artifact: POST / HTTP/1.1 Host: 0a38005e0453f16bc058355500550074.web-security-academy.net Content-Type: application/x-www-form-urlencoded Content-Length: 4 Transfer-Encoding : chunked aa GET /404pls HTTP/1.1 Host: 0acf00f60450a586c32e10f900470091.web-security-academy.net Content-Type: application/x-www-form-urlencoded Content-Length: 20 smuggled=yes 0

**Expected:** returns a 404 response: Now, we can confirm that the web application is vulnerable to H2.

### 3. Exploitation (command 3)

Home page: Burp Suite HTTP history: Let's send that request to Burp Suite's Repeater, and test HTTP request smuggling: Then change the request method to POST: First, we'll test CL.TE (Front-end uses Content-Length header, back-end uses Transfer-Encoding header) HTTP request smuggling. Send an attack request: Send a normal request: Nope. It doesn't work. Next, we'll test TE.CL (Front-end uses Transfer-Encoding header, back-end uses Content-Length header) HTTP request smuggling. Send an attack req Documented artifact: POST / HTTP/2 Host: 0a38005e0453f16bc058355500550074.web-security-academy.net Content-Type: application/x-www-form-urlencoded Transfer-Encoding: chunked 0 smuggled

**Expected:** returns a 404 response: Now, we can confirm that the web application is vulnerable to H2.

### 4. Exploitation

Home page: Burp Suite HTTP history: We can send this request to Burp Suite Repeater to test HTTP request smuggling. Then change the request method to POST: Now, we want to confirm the web application is vulnerable to CL.TE HTTP request smuggling (Front-end uses Content-Length header, back-end uses Transfer-Encoding header). To do so, we can first send an attack request: This request will: The front-end server handles the Content-Length header The back-end server handles the Transfer-Encoding hea Documented artifact: POST / HTTP/1.1 Host: 0a3b0080037a1918c3ed3938006c0073.web-security-academy.net Content-Type: application/x-www-form-urlencoded Content-Length: 32 Transfer-Encoding: chunked 0 GET /404 HTTP/1.1 X-Foo: x

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
