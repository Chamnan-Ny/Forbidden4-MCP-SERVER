# Exploiting HTTP request smuggling to deliver reflected XSS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9E2BCF231A787A5D`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-10/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-10/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting HTTP request smuggling to deliver reflected XSS! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting HTTP request smuggling to deliver reflected XSS! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting HTTP request smuggling to deliver reflected XSS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: In the home page, we can view other posts: And we can leave some comments! View source page: As you can see, there is a userAgent hidden hidden element, which is very interesting. If we can control the User-Agent header, it's vulnerable to reflected XSS!* To do so, use Burp Suite's Repeater and modify the User-Agent header: In here, it's clear that we can control the userAgent's value! Let's modify it to a XSS payload: We can trigger it by visiting it: Nice! We can confirm that the po

Documented artifact:

    Leave a comment
    
        
        
        
        Comment:
        
                Name:
                
                Email:
                
                Website:
                
        Post Comment

### exploitation: Exploitation (command 2)

Home page: In the home page, we can view other posts: And we can leave some comments! View source page: As you can see, there is a userAgent hidden hidden element, which is very interesting. If we can control the User-Agent header, it's vulnerable to reflected XSS!* To do so, use Burp Suite's Repeater and modify the User-Agent header: In here, it's clear that we can control the userAgent's value! Let's modify it to a XSS payload: We can trigger it by visiting it: Nice! We can confirm that the po

Documented artifact:
">

### exploitation: Exploitation (command 3)

Home page: In the home page, we can view other posts: And we can leave some comments! View source page: As you can see, there is a userAgent hidden hidden element, which is very interesting. If we can control the User-Agent header, it's vulnerable to reflected XSS!* To do so, use Burp Suite's Repeater and modify the User-Agent header: In here, it's clear that we can control the userAgent's value! Let's modify it to a XSS payload: We can trigger it by visiting it: Nice! We can confirm that the po

Documented artifact:
POST / HTTP/1.1
Host: 0a840092043241a2c11b44b6007500b3.web-security-academy.net
Content-Type: application/x-www-form-urlencoded
Content-Length: 35
Transfer-Encoding: chunked

0

GET /404pls HTTP/1.1
X-Foo: x

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-10/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-10/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
