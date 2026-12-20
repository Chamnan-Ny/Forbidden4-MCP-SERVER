# Server-side pause-based request smuggling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E79179DE2D420DA8`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-22/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-22/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `csrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Server-side pause-based request smuggling! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Server-side pause-based request smuggling! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for Server-side pause-based request smuggling and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Server-side pause-based desync
- Testing for pause-based CL.0 vulnerabilities
- Testing for pause-based CL.0 vulnerabilities (command 2)
- Testing for pause-based CL.0 vulnerabilities (command 3)

## Tools

burpsuite, python, strings

## Phases

### analysis: Server-side pause-based desync

You can potentially use the pause-based technique to elicit CL.0-like behavior, allowing you to construct server-side request smuggling exploits for websites that may initially appear secure. This is dependent on the following conditions: The front-end server must immediately forward each byte of the request to the back-end rather than waiting until it has received the full request. The front-end server must not (or can be encouraged not to) time out requests before the back-end server. The back

Documented artifact:
POST /example HTTP/1.1
Host: vulnerable-website.com
Connection: keep-alive
Content-Type: application/x-www-form-urlencoded
Content-Length: 34

GET /hopefully404 HTTP/1.1
Foo: x

### analysis: Testing for pause-based CL.0 vulnerabilities

It's possible to test for pause-based CL.0 vulnerabilities using Burp Repeater, but only if the front-end server forwards the back-end's post-timeout response to you the moment it's generated, which isn't always the case. To test it, we can use the Turbo Intruder extension as it lets you pause mid-request then resume regardless of whether you've received a response. In Burp Repeater, create a CL.0 request smuggling probe like we used in the example above, then send it to Turbo Intruder: In Turbo

Documented artifact:
POST /example HTTP/1.1
Host: vulnerable-website.com
Connection: keep-alive
Content-Type: application/x-www-form-urlencoded
Content-Length: 34

GET /hopefully404 HTTP/1.1
Foo: x

### analysis: Testing for pause-based CL.0 vulnerabilities (command 2)

It's possible to test for pause-based CL.0 vulnerabilities using Burp Repeater, but only if the front-end server forwards the back-end's post-timeout response to you the moment it's generated, which isn't always the case. To test it, we can use the Turbo Intruder extension as it lets you pause mid-request then resume regardless of whether you've received a response. In Burp Repeater, create a CL.0 request smuggling probe like we used in the example above, then send it to Turbo Intruder: In Turbo

```py
concurrentConnections=1
requestsPerConnection=100
pipeline=False
```

### analysis: Testing for pause-based CL.0 vulnerabilities (command 3)

It's possible to test for pause-based CL.0 vulnerabilities using Burp Repeater, but only if the front-end server forwards the back-end's post-timeout response to you the moment it's generated, which isn't always the case. To test it, we can use the Turbo Intruder extension as it lets you pause mid-request then resume regardless of whether you've received a response. In Burp Repeater, create a CL.0 request smuggling probe like we used in the example above, then send it to Turbo Intruder: In Turbo

```py
engine.queue(target.req, pauseMarker=['\r\n\r\n'], pauseTime=60000)
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-22/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-22/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
