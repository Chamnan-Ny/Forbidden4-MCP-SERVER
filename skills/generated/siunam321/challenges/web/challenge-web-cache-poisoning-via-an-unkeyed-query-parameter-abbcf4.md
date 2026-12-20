---
id: challenge-web-cache-poisoning-via-an-unkeyed-query-parameter-abbcf4
name: Web cache poisoning via an unkeyed query parameter
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning via an unkeyed query parameter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [web cache poisoning via an unkeyed query parameter, xss, unknown, web, cache, poisoning, unkeyed, query, parameter]
tools: [burpsuite, file, strings]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-4a77afe20a3a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web cache poisoning via an unkeyed query parameter

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-4a77afe20a3a.json` (`TECH-51185523BF72F447`)
**Source validation:** `imported`

## When to use

- Web cache poisoning via an unkeyed query parameter
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Also, it has a canonical element, which pointing to a domain. Maybe it's generated dynamically? To test that, we can add a GET parameter: As you can see, we'll get a cache miss when we change the query string. However, we when get a cache hit, then remove the query string, it won't get reflected to the webpage: This indicates that it is part of the cache key (Included in the cac Documented artifact: ?utm_content='>

**Expected:** we see that the web application is using caches to cache the web content.

### 2. Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Also, it has a canonical element, which pointing to a domain. Maybe it's generated dynamically? To test that, we can add a GET parameter: Can confirm it's generated dynamically. However, we when get a cache hit, then remove the query string, it won't get reflected to the webpage: This indicates that it is part of the cache key (Included in the cache). Now, we need to find an unk Documented artifact: ?utm_content='>

**Expected:** [...] [...]

### 3. Exploitation (command 2)

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Also, it has a canonical element, which pointing to a domain. Maybe it's generated dynamically? To test that, we can add a GET parameter: Can confirm it's generated dynamically. However, we when get a cache hit, then remove the query string, it won't get reflected to the webpage: This indicates that it is part of the cache key (Included in the cache). Now, we need to find an unk

```bash
const setCountryCookie = (country) => { document.cookie = 'country=' + country; };
const setLangCookie = (lang) => { document.cookie = 'lang=' + lang; };
setCountryCookie({"country":"United Kingdom"});
```

**Expected:** [...] [...]

### 4. Exploitation (command 3)

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Also, it has a canonical element, which pointing to a domain. Maybe it's generated dynamically? To test that, we can add a GET parameter: Can confirm it's generated dynamically. However, we when get a cache hit, then remove the query string, it won't get reflected to the webpage: This indicates that it is part of the cache key (Included in the cache). Now, we need to find an unk

```bash
GET /js/geolocate.js?callback=setCountryCookie
```

**Expected:** [...] [...]

### 5. Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Also, it has a canonical element, which pointing to a domain, and an element. /js/geolocate.js: Now, we can test the canonical element is generated dynamically or not: Yes, it's dynamically generated! Let's test the string query is keyed or not: When we get a cache hit, then remove the query string, it won't get reflected to the web page. That being said, query strings are keyed

```bash
const setCountryCookie = (country) => { document.cookie = 'country=' + country; };
const setLangCookie = (lang) => { document.cookie = 'lang=' + lang; };
setCountryCookie({"country":"United Kingdom"});
```

**Expected:** we see that the web application is using caches to cache the web content.

## Placeholders to review

`GET`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
