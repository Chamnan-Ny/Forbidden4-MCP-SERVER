# Web cache poisoning via an unkeyed query string

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-53DEE02F5A72600C`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Poisoning/Cache-5/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning via an unkeyed query string! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning via an unkeyed query string! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Web cache poisoning via an unkeyed query string and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Identify an exploitable gadget

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. View source page: As you can see, it has a canonical element, which pointing to a domain. It seems the href attribute is dynamically generated? Now, we can try to find that cache key flaw. Generally speaking, websites take most of their input from the URL path and the query string. As a result, this is a well-trodden attack surface for various hacking techniques. However, as the

**Expected:** [...]

[...]

### exploitation: Identify an exploitable gadget

Now, we can try to exploit the canonical element! When we get a cache miss, our injected parameter is reflected to the href attribute in the canonical element: When removed the parameter after getting cached, the GET parameter is still there: Armed with above information, we can try to inject an XSS payload by escaping the element, and poison the cache: Note: You need to remove the cache buster. Now, when we visit the home page: It triggers the XSS payload!

Documented artifact:
?payload='>

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Poisoning/Cache-5/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
