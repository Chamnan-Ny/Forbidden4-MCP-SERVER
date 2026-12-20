# 0 search results for 'alert(document.domain)'

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-462DFADE0AA97D4A`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-11/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-11/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for 0 search results for 'alert(document.domain)'.

## Concept

Public write-up for 0 search results for 'alert(document.domain)'.

## Objective

Reproduce the documented solution for 0 search results for 'alert(document.domain)' and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
In here, we see the **AngularJS JavaScript library is being used, and the `

` tag is in `ng-app` directive.**

**Let's try to inject some JavaScript code:**

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** **View source page:**

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
As you can see, the `<>` is HTML encoded.

**However, since AngularJS is being used, we can execute JavaScript expressions within double curly braces:** (From [PayloadAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/XSS%20Injection/XSS%20in%20Angular.md#storedreflected-xss---simple-alert-in-angularjs))

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:

We did it!

# What we've learned:

1. DOM XSS in AngularJS expression with angle brackets and double quotes HTML-encoded

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-11/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-11/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
