---
id: challenge-discovering-vulnerabilities-quickly-with-targeted-scanning-5de692
name: Discovering vulnerabilities quickly with targeted scanning
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Discovering vulnerabilities quickly with targeted scanning! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆
category: web
triggers: [discovering vulnerabilities quickly with targeted scanning, sql_injection, unknown, discovering, vulnerabilities, quickly, targeted, scanning]
tools: [burpsuite, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-f5cc2aa8e52a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Discovering vulnerabilities quickly with targeted scanning

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-f5cc2aa8e52a.json` (`TECH-E3AC8616EEBB9A82`)
**Source validation:** `imported`

## When to use

- Discovering vulnerabilities quickly with targeted scanning
- sql_injection
- Unknown

## Steps

### 1. Scanning a specific request

When you come across an interesting function or behavior, your first instinct may be to send the relevant requests to Repeater or Intruder and investigate further. But it's often beneficial to hand the request to Burp Scanner as well. It can get to work on the more repetitive aspects of testing while you put your skills to better use elsewhere. If you right-click on a request and select Do active scan, Burp Scanner will use its default configuration to audit only this request. This may not catch Documented artifact:

### 2. Out-of-band resource load

Out-of-band resource load arises when it is possible to induce an application to fetch content from an arbitrary external location, and incorporate that content into the application's own response(s). That sounds like an SSRF attack but external location, we can try to exploit that! To do so, we can try to fetch internal /etc/passwd content: "Content is not allowed in prolog"?? If you take a closer look at the payload, it's using *XInclude*. Documented artifact:

### 3. XInclude attacks

Some applications receive client-submitted data, embed it on the server-side into an XML document, and then parse the document. An example of this occurs when client-submitted data is placed into a back-end SOAP request, which is then processed by the backend SOAP service. In this situation, you cannot carry out a classic XXE attack, because you don't control the entire XML document and so cannot define or modify a DOCTYPE element. However, you might be able to use XInclude instead. XInclude is Documented artifact:

### 4. XInclude attacks (command 2)

Some applications receive client-submitted data, embed it on the server-side into an XML document, and then parse the document. An example of this occurs when client-submitted data is placed into a back-end SOAP request, which is then processed by the backend SOAP service. In this situation, you cannot carry out a classic XXE attack, because you don't control the entire XML document and so cannot define or modify a DOCTYPE element. However, you might be able to use XInclude instead. XInclude is Documented artifact:

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
