# Falling Slowly... Again

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9402AF5C19CE3B4C`
> Repository: Dvd848/CTFs
> Original path: 2024_GoogleCTF_BQ/Falling_Slowly_Again.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/Falling_Slowly_Again.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 2024 GoogleCTF BQ
**Difficulty:** 

## Description

This site boasts a defense against XSS, but its security is like a falling leaf – slow and predictable. It relies on a mechanism that, while sound in theory, has a fatal flaw in its execution. Can you exploit this weakness to inject your own malicious code and take control? A website was attached.

## Concept

This site boasts a defense against XSS, but its security is like a falling leaf – slow and predictable. It relies on a mechanism that, while sound in theory, has a fatal flaw in its execution. Can you exploit this weakness to inject your own malicious code and take control? A website was attached.

## Objective

Reproduce the documented solution for Falling Slowly... Again and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, file

## Phases

### exploitation: Solution

A simple file was attached. It contained two forms: Submitting a name returned a new HTML page with the name embedded into it: What happens if we try to submit some XSS? Well, it's there indeed, but nothing happens because of the CSP: The CSP restricts the sources from which scripts can be loaded, allowing in this case scripts from the same origin ('self') and those that match the specified nonce. The thing with a nonce, though, is that you're supposed to use it, well, once: So if the nonce is p

Documented artifact:

    Your name:
    
    

    Send link to the admin:

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/google/Falling_Slowly_Again]
└─$ curl -s -I https://once-web.2024-bq.ctfcompetition.com/ | grep security
content-security-policy: default-src 'self'; script-src 'self' 'nonce-bO4ppxGUAjltHc4UXpjG6ggg'; style-src 'self' 'nonce-bO4ppxGUAjltHc4UXpjG6ggg'; connect-src *;

**Fallback:** if we try to submit some XSS? Well, it's there indeed, but nothing happens because of the CSP: The CSP restricts the sources from which scripts can be loaded, allowing in this case scripts from the same origin ('self') and those that match the specified nonce.

### exploitation: Solution (command 2)

A simple file was attached. It contained two forms: Submitting a name returned a new HTML page with the name embedded into it: What happens if we try to submit some XSS? Well, it's there indeed, but nothing happens because of the CSP: The CSP restricts the sources from which scripts can be loaded, allowing in this case scripts from the same origin ('self') and those that match the specified nonce. The thing with a nonce, though, is that you're supposed to use it, well, once: So if the nonce is p

```bash
┌──(user@kali3)-[/media/sf_CTFs/google/Falling_Slowly_Again]
└─$ curl -s "https://once-web.2024-bq.ctfcompetition.com/?name=Test" | grep Hello -A 1 -B 1
    
        Hello Test
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/google/Falling_Slowly_Again]
└─$ curl -s -I https://once-web.2024-bq.ctfcompetition.com/ | grep security
content-security-policy: default-src 'self'; script-src 'self' 'nonce-bO4ppxGUAjltHc4UXpjG6ggg'; style-src 'self' 'nonce-bO4ppxGUAjltHc4UXpjG6ggg'; connect-src *;

**Fallback:** if we try to submit some XSS? Well, it's there indeed, but nothing happens because of the CSP: The CSP restricts the sources from which scripts can be loaded, allowing in this case scripts from the same origin ('self') and those that match the specified nonce.

### exploitation: Solution (command 3)

A simple file was attached. It contained two forms: Submitting a name returned a new HTML page with the name embedded into it: What happens if we try to submit some XSS? Well, it's there indeed, but nothing happens because of the CSP: The CSP restricts the sources from which scripts can be loaded, allowing in this case scripts from the same origin ('self') and those that match the specified nonce. The thing with a nonce, though, is that you're supposed to use it, well, once: So if the nonce is p

```bash
┌──(user@kali3)-[/media/sf_CTFs/google/Falling_Slowly_Again]
└─$ curl -s "https://once-web.2024-bq.ctfcompetition.com/" --get --data-urlencode "name=alert(1)" | grep Hello -A 1 -B 1
    
        Hello alert(1)
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/google/Falling_Slowly_Again]
└─$ curl -s -I https://once-web.2024-bq.ctfcompetition.com/ | grep security
content-security-policy: default-src 'self'; script-src 'self' 'nonce-bO4ppxGUAjltHc4UXpjG6ggg'; style-src 'self' 'nonce-bO4ppxGUAjltHc4UXpjG6ggg'; connect-src *;

**Fallback:** if we try to submit some XSS? Well, it's there indeed, but nothing happens because of the CSP: The CSP restricts the sources from which scripts can be loaded, allowing in this case scripts from the same origin ('self') and those that match the specified nonce.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_GoogleCTF_BQ/Falling_Slowly_Again.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/Falling_Slowly_Again.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
