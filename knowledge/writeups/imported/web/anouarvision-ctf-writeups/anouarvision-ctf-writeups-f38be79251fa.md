# Just a Reminder...

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA1617BCF991E04E`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/03 - JustAReminder/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/03%20-%20JustAReminder/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I found a login form on an unnamed site, but I have no idea what the credentials are... Would you try logging in for me?

## Concept

I found a login form on an unnamed site, but I have no idea what the credentials are... Would you try logging in for me?

## Objective

Reproduce the documented solution for Just a Reminder... and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Analyze the source code
- Step 1 — Analyze the source code (command 2)
- Step 2 — Decrypt the password

## Tools

file

## Phases

### exploitation: Step 1 — Analyze the source code

Opening the browser DevTools (F12 → Sources) and reading default.js, we find the login_check() function that handles authentication entirely on the client side. Two key pieces of information stand out immediately: Username — hardcoded in plaintext: Password — AES-encrypted, but the key is defined in the same file:

```javascript
username_field.value === 'admin'
```

### exploitation: Step 1 — Analyze the source code (command 2)

Opening the browser DevTools (F12 → Sources) and reading default.js, we find the login_check() function that handles authentication entirely on the client side. Two key pieces of information stand out immediately: Username — hardcoded in plaintext: Password — AES-encrypted, but the key is defined in the same file:

```javascript
var s3cr37 = 'ML4czctKUzigEeuR';
// ...
AES_decrypt('U2FsdGVkX1/JEKDXgPl2RqtEgj0LMdp8/Q1FQelH7whIP49sq+WvNOeNjjXwmdrl', s3cr37)
```

### exploitation: Step 2 — Decrypt the password

Since the CryptoJS library is already loaded on the page, we can decrypt the password directly from the browser console (F12 → Console): The result is: v3ry_l337_p455w0rd_!

```javascript
var key = 'ML4czctKUzigEeuR';
var encrypted = 'U2FsdGVkX1/JEKDXgPl2RqtEgj0LMdp8/Q1FQelH7whIP49sq+WvNOeNjjXwmdrl';
CryptoJS.AES.decrypt(encrypted, key).toString(CryptoJS.enc.Utf8);
```

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/03 - JustAReminder/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/03%20-%20JustAReminder/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
