# Reflected XSS protected by CSP, with CSP bypass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1221A04A4F437708`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-30/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-30/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS protected by CSP, with CSP bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS protected by CSP, with CSP bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Reflected XSS protected by CSP, with CSP bypass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. Burp Suite HTTP history: We can see that the CSP (Content Security Policy) is enabled: Notice that the script-src is set to self, which means only allow JavaScript to be loaded from the same origin as the page itself. However, we also can see there is a report-uri directive, which reflects input into the actual policy. If the site reflects a parameter that we can

Documented artifact:
Content-Security-Policy: default-src 'self'; object-src 'none';script-src 'self'; style-src 'self'; report-uri /csp-report?token=

### exploitation: Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. Burp Suite HTTP history: We can see that the CSP (Content Security Policy) is enabled: Notice that the script-src is set to self, which means only allow JavaScript to be loaded from the same origin as the page itself. However, we also can see there is a report-uri directive, which reflects input into the actual policy. If the site reflects a parameter that we can

Documented artifact:
/?token=;script-src-elem 'unsafe-inline'&search=alert(document.domain)

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-30/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-30/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
