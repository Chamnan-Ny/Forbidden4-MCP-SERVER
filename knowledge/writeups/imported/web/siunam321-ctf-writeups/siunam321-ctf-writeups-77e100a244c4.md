# OS command injection, simple case

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-725B50384FDE236F`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/OS-Command-Injection/OSCI-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/OS-Command-Injection/OSCI-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: OS command injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: OS command injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for OS command injection, simple case and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Product stock checker: Let's click the Check stock button, and intercept the request via Burp Suite: When we clicked that button, it'll send a POST request to /product/stock, with parameter productId=1 and storeId=1. Let's test for command injection: As you can see, when we provide single quote, it triggers an sh shell error! Which indicates that the storeId parameter is vulnerable to OS command injection! Let's execute whoami command via &&, which tells the sh shell also run this com

```bash
&& whoami
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/OS-Command-Injection/OSCI-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/OS-Command-Injection/OSCI-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
