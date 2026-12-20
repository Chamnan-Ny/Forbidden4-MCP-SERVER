---
id: challenge-ssrf-via-flawed-request-parsing-d89a4e
name: SSRF via flawed request parsing
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SSRF via flawed request parsing! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [ssrf via flawed request parsing, ssrf, unknown, flawed, request, parsing]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-071d34418ee9
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SSRF via flawed request parsing

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-071d34418ee9.json` (`TECH-24A9B19FFE1C6350`)
**Source validation:** `imported`

## When to use

- SSRF via flawed request parsing
- ssrf
- Unknown

## Steps

### 1. Supply an absolute URL

Although the request line typically specifies a relative path on the requested domain, many servers are also configured to understand requests for absolute URLs. The ambiguity caused by supplying both an absolute URL and a Host header can also lead to discrepancies between different systems. Officially, the request line should be given precedence when routing the request but, in practice, this isn't always the case. You can potentially exploit these discrepancies in much the same way as duplicat Documented artifact: GET https://0acb003203d56259c1f12b0600bb0082.web-security-academy.net/ HTTP/1.1 Host: 0acb003203d56259c1f12b0600bb0082.web-security-academy.net

**Expected:** From: 1 To: 254 Step: 1

### 2. Supply an absolute URL (command 2)

Although the request line typically specifies a relative path on the requested domain, many servers are also configured to understand requests for absolute URLs. The ambiguity caused by supplying both an absolute URL and a Host header can also lead to discrepancies between different systems. Officially, the request line should be given precedence when routing the request but, in practice, this isn't always the case. You can potentially exploit these discrepancies in much the same way as duplicat Documented artifact: GET https://0acb003203d56259c1f12b0600bb0082.web-security-academy.net/ HTTP/1.1 Host: 9eoz6ajl2tt0qp3za6smz1jdy440ssgh.oastify.com

**Expected:** From: 1 To: 254 Step: 1

### 3. Supply an absolute URL (command 3)

Although the request line typically specifies a relative path on the requested domain, many servers are also configured to understand requests for absolute URLs. The ambiguity caused by supplying both an absolute URL and a Host header can also lead to discrepancies between different systems. Officially, the request line should be given precedence when routing the request but, in practice, this isn't always the case. You can potentially exploit these discrepancies in much the same way as duplicat Documented artifact: POST https://0acb003203d56259c1f12b0600bb0082.web-security-academy.net/admin/delete HTTP/1.1 Host: {target_ip} Content-Type: application/x-www-form-urlencoded Content-Length: 53 csrf=BJ4knqqhfxImMkWSPkCbWxxnExwdBDfd&username=carlos

**Expected:** From: 1 To: 254 Step: 1

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
