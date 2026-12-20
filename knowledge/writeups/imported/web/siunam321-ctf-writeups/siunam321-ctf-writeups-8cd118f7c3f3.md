# Stored XSS into onclick event with angle brackets and double quotes HTML-encoded and single quotes and backslash escaped

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-614894B915859515`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-23/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-23/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Stored XSS into onclick event with angle brackets and double quotes HTML-encoded and single quotes and backslash escaped! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Stored XSS into onclick event with angle brackets and double quotes HTML-encoded and single quotes and backslash escaped! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Stored XSS into onclick event with angle brackets and double quotes HTML-encoded and single quotes and backslash escaped and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In here, we can view one of those posts: And we can leave some comments. Let's try to inject an XSS payload in the Website field: As you can see, our input is inside the tag's onclick event. Let's try to break out of that JavaScript code: So the result will be: However, our ' is HTML encoded. Let's try to escape that via \: Hmm... It escaped our \ too. Now, when the browser has parsed out the HTML tags and attributes within a response, it will perform HTML-decoding of tag attribute va

```js
var tracker={track(){}};tracker.track('');
```

### exploitation: Exploitation (command 2)

Home page: In here, we can view one of those posts: And we can leave some comments. Let's try to inject an XSS payload in the Website field: As you can see, our input is inside the tag's onclick event. Let's try to break out of that JavaScript code: So the result will be: However, our ' is HTML encoded. Let's try to escape that via \: Hmm... It escaped our \ too. Now, when the browser has parsed out the HTML tags and attributes within a response, it will perform HTML-decoding of tag attribute va

```js
';+alert(document.domain)+';
```

### exploitation: Exploitation (command 3)

Home page: In here, we can view one of those posts: And we can leave some comments. Let's try to inject an XSS payload in the Website field: As you can see, our input is inside the tag's onclick event. Let's try to break out of that JavaScript code: So the result will be: However, our ' is HTML encoded. Let's try to escape that via \: Hmm... It escaped our \ too. Now, when the browser has parsed out the HTML tags and attributes within a response, it will perform HTML-decoding of tag attribute va

```js
var tracker={track(){}};tracker.track('';+alert(document.domain)+';');
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-23/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-23/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
