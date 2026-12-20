# Blind OS command injection with output redirection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7314094116CAB8F9`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/OS-Command-Injection/OSCI-3/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/OS-Command-Injection/OSCI-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Blind OS command injection with output redirection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Blind OS command injection with output redirection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Blind OS command injection with output redirection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

file

## Phases

### exploitation: Exploitation

Home page: Feedback page: In the previous lab, we found that the email parameter is vulnerable to blind OS command injection: Payload: Now, instead of triggering a time delay, we can also redirect the command's output to a file, and stored it to where we can access. Typically you'll stored the output to a static file, like images. In the home page, we can see there are some product images: Let's find where they are: As you can see, they are at /image. To redirect command's output to a file, we c

```bash
|| ping -c 10 127.0.0.1%0a
```

**Expected:** output to a file, and stored it to where we can access.

### exploitation: Exploitation (command 2)

Home page: Feedback page: In the previous lab, we found that the email parameter is vulnerable to blind OS command injection: Payload: Now, instead of triggering a time delay, we can also redirect the command's output to a file, and stored it to where we can access. Typically you'll stored the output to a static file, like images. In the home page, we can see there are some product images: Let's find where they are: As you can see, they are at /image. To redirect command's output to a file, we c

```bash
|| whoami > /var/www/images/whoami.txt%0a
```

**Expected:** output to a file, and stored it to where we can access.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/OS-Command-Injection/OSCI-3/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/OS-Command-Injection/OSCI-3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
