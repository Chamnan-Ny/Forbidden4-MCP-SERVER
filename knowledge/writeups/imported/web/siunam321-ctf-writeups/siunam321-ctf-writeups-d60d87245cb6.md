# Web cache poisoning with multiple headers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-52C6E5DC1F10BB6B`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Poisoning/Cache-3/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning with multiple headers! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning with multiple headers! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Web cache poisoning with multiple headers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite, file

## Phases

### exploitation: Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. View source page: In here, we see there is a JavaScript file is loaded: Which is a document.write sink (Dangerous function) that writes an element to the web page. Now, what if I change the scheme from HTTPS to HTTP? To do so, we could use a HTTP header called X-Forwarded-Scheme: As you can see, we're redirecting to HTTPS scheme. So, the web application enforced a secure communi

Documented artifact:

**Expected:** we see that the web application is using caches to cache the web content.

### exploitation: Exploitation (command 2)

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. View source page: In here, we see there is a JavaScript file is loaded: Which is a document.write sink (Dangerous function) that writes an element to the web page. Now, what if I change the scheme from HTTPS to HTTP? To do so, we could use a HTTP header called X-Forwarded-Scheme: As you can see, we're redirecting to HTTPS scheme. So, the web application enforced a secure communi

```js
document.write('');
```

**Expected:** we see that the web application is using caches to cache the web content.

### exploitation: Exploitation (command 3)

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. View source page: In here, we see there is a JavaScript file is loaded: Which is a document.write sink (Dangerous function) that writes an element to the web page. Now, what if I change the scheme from HTTPS to HTTP? To do so, we could use a HTTP header called X-Forwarded-Scheme: As you can see, we're redirecting to HTTPS scheme. So, the web application enforced a secure communi

```js
document.write('alert(document.cookie)');
```

**Expected:** we see that the web application is using caches to cache the web content.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Poisoning/Cache-3/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
