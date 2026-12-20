# Cache key injection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B6E51756AF2472F`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Poisoning/Cache-12/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-12/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Cache key injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Cache key injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Objective

Reproduce the documented solution for Cache key injection and recover the flag.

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

Home page: Burp Suite HTTP history: When we go to /, if we're not authenticated, we'll redirected to /login with parameter lang=en. Also, the /login/'s parameter lang doesn't allow to be cached. Moreover, the Vary header is set to Origin. The Vary header specifies a list of additional headers that should be treated as part of the cache key even if they are normally unkeyed. Hence, in this case, the Origin header is keyed. View source page: As you can see, it has a canonical element, and loaded a

```js
document.cookie = 'lang=en';
```

**Expected:** [...]

...
Access-Control-Allow-Origin: x
[...]
Content-Length: 8

alert(1)

### exploitation: Exploitation (command 2)

Home page: Burp Suite HTTP history: When we go to /, if we're not authenticated, we'll redirected to /login with parameter lang=en. Also, the /login/'s parameter lang doesn't allow to be cached. Moreover, the Vary header is set to Origin. The Vary header specifies a list of additional headers that should be treated as part of the cache key even if they are normally unkeyed. Hence, in this case, the Origin header is keyed. View source page: As you can see, it has a canonical element, and loaded a

Documented artifact:
'/>alert(1)

**Expected:** [...]

...
Access-Control-Allow-Origin: x
[...]
Content-Length: 8

alert(1)

### exploitation: Exploitation (command 3)

Home page: Burp Suite HTTP history: When we go to /, if we're not authenticated, we'll redirected to /login with parameter lang=en. Also, the /login/'s parameter lang doesn't allow to be cached. Moreover, the Vary header is set to Origin. The Vary header specifies a list of additional headers that should be treated as part of the cache key even if they are normally unkeyed. Hence, in this case, the Origin header is keyed. View source page: As you can see, it has a canonical element, and loaded a

```bash
/login?lang=en?utm_content=test
```

**Expected:** [...]

...
Access-Control-Allow-Origin: x
[...]
Content-Length: 8

alert(1)

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Poisoning/Cache-12/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-12/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
