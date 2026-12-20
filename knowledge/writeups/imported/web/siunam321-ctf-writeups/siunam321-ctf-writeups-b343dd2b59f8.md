# Blind OS command injection with time delays

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13F919A25BEF2BEC`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/OS-Command-Injection/OSCI-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/OS-Command-Injection/OSCI-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Blind OS command injection with time delays! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Blind OS command injection with time delays! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Blind OS command injection with time delays and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Feedback page: Let's try to submit a feedback, and intercept the request via Burp Suite: When we clicked the Submit feedback button, it'll send a POST request to /feedback/submit, with parameter csrf, name, email, subject, and message. Let's test for OS command injection! The email, subject and message parameters seems interesting, it might be parsed to a shell command call mail. If in that case, we can try to injection a payload: In here, we pipe(parse) the previous command into ping

```bash
|| ping -c 10 127.0.0.1%0a
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/OS-Command-Injection/OSCI-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/OS-Command-Injection/OSCI-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
