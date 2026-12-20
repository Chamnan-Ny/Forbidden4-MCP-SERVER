---
id: challenge-http-2-request-smuggling-via-crlf-injection-19cce3
name: HTTP/2 request smuggling via CRLF injection
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: HTTP/2 request smuggling via CRLF injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [http 2 request smuggling via crlf injection, general, unknown, http, request, smuggling, crlf, injection]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-95865e1409df
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# HTTP/2 request smuggling via CRLF injection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-95865e1409df.json` (`TECH-EE174A90A100285A`)
**Source validation:** `imported`

## When to use

- HTTP/2 request smuggling via CRLF injection
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Login page: In here, the web application has a login page. That being said, if we can capture other user's requests, we could potentially takeover their account. To do so, we can try to do HTTP request smuggling. First, test the web application accept HTTP/2 (HTTP version 2) or not: To send HTTP/2 requests using Burp Repeater, you need to enable the Allow HTTP/2 ALPN override option and manually change the protocol to HTTP/2 using the Inspector. As you can see, it accepts HTTP/2. Now, Documented artifact: POST / HTTP/2 Host: 0a5e001603e9ba1cc0630ad000180094.web-security-academy.net Content-Type: application/x-www-form-urlencoded Content-Length: 0 GET /404pls HTTP/1.1 Host: 0a5e001603e9ba1cc0630ad000180094.web-security-academy.net Content-Length: 25 smuggled=yes

**Expected:** Return \r, Line Feed \n) injection? Even if websites take steps to prevent basic H2.

### 2. Exploitation (command 2)

Home page: Login page: In here, the web application has a login page. That being said, if we can capture other user's requests, we could potentially takeover their account. To do so, we can try to do HTTP request smuggling. First, test the web application accept HTTP/2 (HTTP version 2) or not: To send HTTP/2 requests using Burp Repeater, you need to enable the Allow HTTP/2 ALPN override option and manually change the protocol to HTTP/2 using the Inspector. As you can see, it accepts HTTP/2. Now, Documented artifact: POST / HTTP/2 Host: 0a5e001603e9ba1cc0630ad000180094.web-security-academy.net Content-Type: application/x-www-form-urlencoded Content-Length: 35 Transfer-Encoding: chunked 0 GET /404pls HTTP/1.1 X:Foo: x

**Expected:** Return \r, Line Feed \n) injection? Even if websites take steps to prevent basic H2.

### 3. Exploitation (command 3)

Home page: Login page: In here, the web application has a login page. That being said, if we can capture other user's requests, we could potentially takeover their account. To do so, we can try to do HTTP request smuggling. First, test the web application accept HTTP/2 (HTTP version 2) or not: To send HTTP/2 requests using Burp Repeater, you need to enable the Allow HTTP/2 ALPN override option and manually change the protocol to HTTP/2 using the Inspector. As you can see, it accepts HTTP/2. Now, Documented artifact: Foo: bar\nTransfer-Encoding: chunked

**Expected:** Return \r, Line Feed \n) injection? Even if websites take steps to prevent basic H2.

### 4. Exploitation

Home page: Login page: In here, we see the web application has a login page. If we can capture some users' requests, we could hijack their accont! To do so, we can try to exploit HTTP request smuggling vulnerability. Now, we can try to send a HTTP/2 (HTTP version 2) request: Note: To send HTTP/2 requests using Burp Repeater, you need to enable the Allow HTTP/2 ALPN override option and manually change the protocol to HTTP/2 using the Inspector. As you can see, the web application accepts HTTP/2. Documented artifact: POST / HTTP/2 Host: 0a260048048eb6b8c19b638500330014.web-security-academy.net Content-Type: application/x-www-form-urlencoded Content-Length: 0 GET /404pls HTTP/1.1 Host: 0a260048048eb6b8c19b638500330014.web-security-academy.net Content-Length: 25 smuggled=yes

**Expected:** we see the web application has a login page.

### 5. Exploitation (command 2)

Home page: Login page: In here, we see the web application has a login page. If we can capture some users' requests, we could hijack their accont! To do so, we can try to exploit HTTP request smuggling vulnerability. Now, we can try to send a HTTP/2 (HTTP version 2) request: Note: To send HTTP/2 requests using Burp Repeater, you need to enable the Allow HTTP/2 ALPN override option and manually change the protocol to HTTP/2 using the Inspector. As you can see, the web application accepts HTTP/2. Documented artifact: POST / HTTP/2 Host: 0a260048048eb6b8c19b638500330014.web-security-academy.net Content-Type: application/x-www-form-urlencoded Content-Length: 35 Transfer-Encoding: chunked 0 GET /404pls HTTP/1.1 X-Foo: x

**Expected:** we see the web application has a login page.

### 6. Exploitation (command 3)

Home page: Login page: In here, we see the web application has a login page. If we can capture some users' requests, we could hijack their accont! To do so, we can try to exploit HTTP request smuggling vulnerability. Now, we can try to send a HTTP/2 (HTTP version 2) request: Note: To send HTTP/2 requests using Burp Repeater, you need to enable the Allow HTTP/2 ALPN override option and manually change the protocol to HTTP/2 using the Inspector. As you can see, the web application accepts HTTP/2. Documented artifact: :method GET :path / :authority vulnerable-website.com foo bar\r\n \r\n GET /admin HTTP/1.1\r\n Host: vulnerable-website.com

**Expected:** we see the web application has a login page.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
