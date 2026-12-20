# Reflected XSS in canonical link tag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0140F733C1716DFD`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-20/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-20/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS in canonical link tag! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS in canonical link tag! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Reflected XSS in canonical link tag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: View source page: In here, we can see that there is a tag is using canonical link tag. To exploit it, we can try to inject accesskey attribute with an onclick event: Result: Now press: On Windows: Alt + Shift + x On MacOS: Ctrl + Alt + x On Linux: Alt + x Note: It only works in Chrome browser. Nice!

Documented artifact:
Reflected XSS in canonical link tag

### exploitation: Exploitation (command 2)

Home page: View source page: In here, we can see that there is a tag is using canonical link tag. To exploit it, we can try to inject accesskey attribute with an onclick event: Result: Now press: On Windows: Alt + Shift + x On MacOS: Ctrl + Alt + x On Linux: Alt + x Note: It only works in Chrome browser. Nice!

Documented artifact:
/?'accesskey='x'onclick='alert(document.domain)

### exploitation: Exploitation (command 3)

Home page: View source page: In here, we can see that there is a tag is using canonical link tag. To exploit it, we can try to inject accesskey attribute with an onclick event: Result: Now press: On Windows: Alt + Shift + x On MacOS: Ctrl + Alt + x On Linux: Alt + x Note: It only works in Chrome browser. Nice!

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-20/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-20/README.md
- Source: https://0a2200b504a6441cc040ccd100c20002.web-security-academy.net/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
