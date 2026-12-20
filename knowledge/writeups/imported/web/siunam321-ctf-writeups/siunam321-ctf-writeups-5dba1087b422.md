# Reflected XSS into attribute with angle brackets HTML-encoded

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-38CE48085FFDAE3E`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-7/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-7/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into attribute with angle brackets HTML-encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into attribute with angle brackets HTML-encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Reflected XSS into attribute with angle brackets HTML-encoded and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. Let's try to inject an XSS payload: View souce page: Hmm... The angle brackets were HTML encoded! To bypass that, we can use event handler: The above payload creates an onfocus event that will execute JavaScript when the element receives the focus, and also adds the autofocus attribute to try to trigger the onfocus event automatically without any user interaction.

Documented artifact:
alert(document.domain)

### exploitation: Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. Let's try to inject an XSS payload: View souce page: Hmm... The angle brackets were HTML encoded! To bypass that, we can use event handler: The above payload creates an onfocus event that will execute JavaScript when the element receives the focus, and also adds the autofocus attribute to try to trigger the onfocus event automatically without any user interaction.

Documented artifact:

    0 search results for '&lt;script&gt;alert(document.domain)&lt;/script&gt;'

### exploitation: Exploitation (command 3)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. Let's try to inject an XSS payload: View souce page: Hmm... The angle brackets were HTML encoded! To bypass that, we can use event handler: The above payload creates an onfocus event that will execute JavaScript when the element receives the focus, and also adds the autofocus attribute to try to trigger the onfocus event automatically without any user interaction.

Documented artifact:
" autofocus onfocus=alert(document.domain) closeme="

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-7/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-7/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
