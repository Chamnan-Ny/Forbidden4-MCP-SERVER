# Stored XSS into anchor href attribute with double quotes HTML-encoded

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D9AECEA9C04E7FAD`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-8/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-8/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Stored XSS into anchor href attribute with double quotes HTML-encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Stored XSS into anchor href attribute with double quotes HTML-encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Stored XSS into anchor href attribute with double quotes HTML-encoded and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Phases

### exploitation: Exploitation

Home page: In the home page, we can view other posts: And we can leave some comments. Let's try to inject HTML code: View source page: As you can see, our <>" is HTML encoded. However, we can still inject JavaScript code in the tag's href attribute: In here, we're using the javascript pseudo-protocol to execute script. Let's try to exploit it: Boom, we successfully exploited stored XSS.

Documented artifact:

    
    
    &quot;Test&quot;">&lt;h1&gt;"Test"&lt;/h1&gt; | 29 December 2022
    
    &lt;h1&gt;"Test"&lt;/h1&gt;

### exploitation: Exploitation (command 2)

Home page: In the home page, we can view other posts: And we can leave some comments. Let's try to inject HTML code: View source page: As you can see, our <>" is HTML encoded. However, we can still inject JavaScript code in the tag's href attribute: In here, we're using the javascript pseudo-protocol to execute script. Let's try to exploit it: Boom, we successfully exploited stored XSS.

```js
javascript:alert(document.domain)
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-8/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-8/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
