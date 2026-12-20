# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A9E272F540AD2F2`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-3/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS using web messages and JSON.parse! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS using web messages and JSON.parse! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Phases

### exploitation: Exploitation

Home page: View source page: In this web message, it has an event listener that listening for a web message. Then, it'll parse the message as JSON data via JSON.parse. Moreover, the event listener doesn't verify the origin of incoming messages correctly. Also, in the switch statement, it has a case called load-channel. What that case do is to change an

### exploitation: Exploitation (command 2)

Home page: View source page: In this web message, it has an event listener that listening for a web message. Then, it'll parse the message as JSON data via JSON.parse. Moreover, the event listener doesn't verify the origin of incoming messages correctly. Also, in the switch statement, it has a case called load-channel. What that case do is to change an

Documented artifact:
Then host it on the exploit server, and deliver it to victim:

# What we've learned:

1. DOM XSS using web messages and `JSON.parse`

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-3/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
