# Web cache poisoning via an unkeyed query parameter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51185523BF72F447`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Poisoning/Cache-6/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-6/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning via an unkeyed query parameter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning via an unkeyed query parameter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Web cache poisoning via an unkeyed query parameter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite, file, strings

## Phases

### exploitation: Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Also, it has a canonical element, which pointing to a domain. Maybe it's generated dynamically? To test that, we can add a GET parameter: As you can see, we'll get a cache miss when we change the query string. However, we when get a cache hit, then remove the query string, it won't get reflected to the webpage: This indicates that it is part of the cache key (Included in the cac

Documented artifact:
?utm_content='>

**Expected:** we see that the web application is using caches to cache the web content.

### exploitation: Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Also, it has a canonical element, which pointing to a domain. Maybe it's generated dynamically? To test that, we can add a GET parameter: Can confirm it's generated dynamically. However, we when get a cache hit, then remove the query string, it won't get reflected to the webpage: This indicates that it is part of the cache key (Included in the cache). Now, we need to find an unk

Documented artifact:
?utm_content='>

**Expected:** [...]

[...]

### exploitation: Exploitation (command 2)

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Also, it has a canonical element, which pointing to a domain. Maybe it's generated dynamically? To test that, we can add a GET parameter: Can confirm it's generated dynamically. However, we when get a cache hit, then remove the query string, it won't get reflected to the webpage: This indicates that it is part of the cache key (Included in the cache). Now, we need to find an unk

```js
const setCountryCookie = (country) => { document.cookie = 'country=' + country; };
const setLangCookie = (lang) => { document.cookie = 'lang=' + lang; };
setCountryCookie({"country":"United Kingdom"});
```

**Expected:** [...]

[...]

### exploitation: Exploitation (command 3)

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Also, it has a canonical element, which pointing to a domain. Maybe it's generated dynamically? To test that, we can add a GET parameter: Can confirm it's generated dynamically. However, we when get a cache hit, then remove the query string, it won't get reflected to the webpage: This indicates that it is part of the cache key (Included in the cache). Now, we need to find an unk

```js
GET /js/geolocate.js?callback=setCountryCookie
```

**Expected:** [...]

[...]

### exploitation: Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Also, it has a canonical element, which pointing to a domain, and an element. /js/geolocate.js: Now, we can test the canonical element is generated dynamically or not: Yes, it's dynamically generated! Let's test the string query is keyed or not: When we get a cache hit, then remove the query string, it won't get reflected to the web page. That being said, query strings are keyed

```js
const setCountryCookie = (country) => { document.cookie = 'country=' + country; };
const setLangCookie = (lang) => { document.cookie = 'lang=' + lang; };
setCountryCookie({"country":"United Kingdom"});
```

**Expected:** we see that the web application is using caches to cache the web content.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Poisoning/Cache-6/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-6/README.md
- Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-7/README.md
- Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-8/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
