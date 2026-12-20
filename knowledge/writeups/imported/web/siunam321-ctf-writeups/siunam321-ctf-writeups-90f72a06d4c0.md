# Exploiting exact-match cache rules for web cache deception

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1DDA59AB254A8829`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Deception/WCD-5/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Deception/WCD-5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting exact-match cache rules for web cache deception! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting exact-match cache rules for web cache deception! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting exact-match cache rules for web cache deception and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite, file

## Phases

### exploitation: Exploitation

Let's try to cache the victim's profile page, and see what'll happen. First, modify the response header to this: Then, click button "Deliver exploit to victim": After that, before the cache expired, go to /my-account;%2f%2e%2e%2ffavicon.ico to visit the cached response: As you can see, the victim in this case is administrator and we got the CSRF token. After the second try, the CSRF token didn't change at all. With that said, we can use administrator's CSRF token to update his email! CSRF Payloa

Documented artifact:

  Email
  
  
   Update email 

  csrfForm.submit();

**Expected:** HTTP/1.1 301 Moved Permanently
Location: https://0ab6002d0430479d8014a882002800d7.web-security-academy.net/my-account;%2f%2e%2e%2ffavicon.ico
...
HTTP/1.1 200 OK
Content-Type: text/html

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Deception/WCD-5/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Deception/WCD-5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
