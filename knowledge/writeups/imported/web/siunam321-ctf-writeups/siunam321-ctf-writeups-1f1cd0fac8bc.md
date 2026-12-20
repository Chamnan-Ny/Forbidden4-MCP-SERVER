# Server-side template injection in an unknown language with a documented exploit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F337FC30AC8EFC4A`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Server-Side-Template-Injection/SSTI-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Template-Injection/SSTI-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Server-side template injection in an unknown language with a documented exploit! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Server-side template injection in an unknown language with a documented exploit! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Server-side template injection in an unknown language with a documented exploit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

file

## Phases

### exploitation: Exploitation

Home page: First, we need to detect is there any Server-Side Template Injection(SSTI) vulnerability in this web application. After poking around, we can see this: When we clicked one of those products that are out of stock, it'll redirect us to /, with GET parameter /message. Let's find out is it vulnerable: Yes, it's vulnerable to SSTI! This template engine is Handlebars, which is written in JavaScript. However, this template engine's remote code execution is very tricky. In PayloadAllTheThings

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Server-Side-Template-Injection/SSTI-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Template-Injection/SSTI-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
