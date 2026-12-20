# Reflected XSS in a JavaScript URL with some characters blocked

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13BD9DF3069FE0BF`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-26/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-26/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS in a JavaScript URL with some characters blocked! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS in a JavaScript URL with some characters blocked! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Objective

Reproduce the documented solution for Reflected XSS in a JavaScript URL with some characters blocked and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In the home page, we can view one of those posts: View source page: In the Back to Blog tag link, it's using a JavaScript code, which sends a POST request to /analytics with parameter /post?postId=2. Let's try to inject JavaScript code in /post?postId=2 GET parameter: Hmm... Looks like we first need to bypass the Invalid blog post ID. To do so, I'll try to close the JavaScript URL via ', with HTML encoding: Let's try to inject a XSS payload: However, the parentheses (()) are missing.

Documented artifact:

     window.location = '/')">Back to Blog

**Expected:** &%27;

### exploitation: Exploitation (command 2)

Home page: In the home page, we can view one of those posts: View source page: In the Back to Blog tag link, it's using a JavaScript code, which sends a POST request to /analytics with parameter /post?postId=2. Let's try to inject JavaScript code in /post?postId=2 GET parameter: Hmm... Looks like we first need to bypass the Invalid blog post ID. To do so, I'll try to close the JavaScript URL via ', with HTML encoding: Let's try to inject a XSS payload: However, the parentheses (()) are missing.

```js
2&%27},x=x=>{throw/**/onerror=alert,1337},toString=x,window+'',{x:'
```

**Expected:** &%27;

### exploitation: Exploitation (command 3)

Home page: In the home page, we can view one of those posts: View source page: In the Back to Blog tag link, it's using a JavaScript code, which sends a POST request to /analytics with parameter /post?postId=2. Let's try to inject JavaScript code in /post?postId=2 GET parameter: Hmm... Looks like we first need to bypass the Invalid blog post ID. To do so, I'll try to close the JavaScript URL via ', with HTML encoding: Let's try to inject a XSS payload: However, the parentheses (()) are missing.

```js
javascript:fetch('/analytics', {method:'post',body:'/post/postId=2'},x=x=>{throw/**/onerror=alert,1337},toString=x,window+'',{x:''}).finally(_ => window.location = '/')
```

**Expected:** &%27;

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-26/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-26/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
