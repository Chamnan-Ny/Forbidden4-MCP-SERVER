# Exploiting origin server normalization for web cache deception

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35FD7F8E5A783277`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Deception/WCD-3/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Deception/WCD-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting origin server normalization for web cache deception! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting origin server normalization for web cache deception! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting origin server normalization for web cache deception and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploiting Normalization By the Origin Server
- Exploitation

## Tools

burpsuite, file

## Phases

### exploitation: Exploiting Normalization By the Origin Server

If the origin server resolves encoded dot-segments, but the cache doesn't, we can attempt to exploit the discrepancy by constructing a payload according to the following structure: //..%2f. For example, consider the payload /assets/..%2fprofile: The cache interprets the path as: /assets/..%2fprofile The origin server interprets the path as: /profile The origin server returns the dynamic profile information, which is stored in the cache. In our case, we can exploit the discrepancy by the followin

Documented artifact:
GET /resources/..%2fmy-account HTTP/2
Host: 0aa1004104cb94ff80c4ee10001a0010.web-security-academy.net

**Expected:** returns the dynamic profile information, which is stored in the cache.

### exploitation: Exploitation

Armed with above information, we can steal carlos's API key via the discrepancy in normalization by the origin server. To do so, we can: 1. Trick the victim to visit /resources/..%2fmy-account, which caches the response of the API key 2. We, attacker, visit /resources/..%2fmy-account to retrieve the cached response We can also test it before exploiting it on the victim side. Send the following request: Then remove the Cookie request header: As you can see, we successfully retrieved the cached re

**Expected:** HTTP/1.1 301 Moved Permanently
Location: https://0aa1004104cb94ff80c4ee10001a0010.web-security-academy.net/resources/..%2fmy-account

### exploitation: Exploitation

Armed with the above information, we can steal user carlos's API key via: 1. Trick the victim to visit /my-account%23%%2f%2e%2e%2fresources, which caches the response of the API key 2. We, attacker, go to /my-account%23%%2f%2e%2e%2fresources to retrieve the cached response To test it, we can send the following request: Then remove the Cookie request header: Nice! It cached our API key response! To steal carlos's API key, we can go to our exploit server and modify the server response to this: The

**Expected:** HTTP/1.1 301 Moved Permanently
Location: https://0acb00210428b48e80e535cd007a00af.web-security-academy.net/my-account%23%%2f%2e%2e%2fresources

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Deception/WCD-3/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Deception/WCD-3/README.md
- Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Deception/WCD-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
