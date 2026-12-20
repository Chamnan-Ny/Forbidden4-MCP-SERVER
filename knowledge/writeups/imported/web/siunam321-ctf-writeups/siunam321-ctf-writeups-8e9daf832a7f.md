# Basic server-side template injection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51C469F23ABED317`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Server-Side-Template-Injection/SSTI-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Template-Injection/SSTI-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Basic server-side template injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Basic server-side template injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Basic server-side template injection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite, file, dig

## Phases

### exploitation: Exploitation

Home page: First, we need to detect does the SSTI(Server-Side Template Injection) vulnerability exist. To do so, we can fuzz the site via ${{

**Expected:** {{7*7}}
${7*7}

### exploitation: Exploitation (command 2)

Home page: First, we need to detect does the SSTI(Server-Side Template Injection) vulnerability exist. To do so, we can fuzz the site via ${{

**Expected:** {{7*7}}
${7*7}

### exploitation: Exploitation (command 3)

Home page: First, we need to detect does the SSTI(Server-Side Template Injection) vulnerability exist. To do so, we can fuzz the site via ${{

**Expected:** {{7*7}}
${7*7}

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Server-Side-Template-Injection/SSTI-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Template-Injection/SSTI-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
