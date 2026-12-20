# DababyWeb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2C2AA2430F972809`
> Repository: blackviking27/CTFs
> Original path: Ritsec 2021/Web/DababyWeb_writeup.md
> Source: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/Ritsec%202021/Web/DababyWeb_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ritsec 2021
**Difficulty:** 

## Description

Dababy wanted to share a message, but he seemed to put it too high up...

## Concept

Dababy wanted to share a message, but he seemed to put it too high up...

## Objective

Reproduce the documented solution for DababyWeb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Visiting the page gives us a website dedicated to dababy and it has 2 links. The first link takes you to a wweb page which takes your input and gives it back in the website and the second link is just a webpage with some text. In first link, If you try to execute some shell commands with functions such as exec, shell_exec and system we get nothing back but there is another way to execute commands in php and that is double backtics. We can execute shell commands as *\ls\*, this gives only a singl

**Expected:** gives us a website dedicated to dababy and it has 2 links.

**Fallback:** If you try to execute some shell commands with functions such as exec, shell_exec and system we get nothing back but there is another way to execute commands in php and that is double backtics.

## Source

- Repository: `blackviking27/CTFs`
- Path: `Ritsec 2021/Web/DababyWeb_writeup.md`
- Commit: `0d046ea37c80546455805106ad6c6e520049f9c9`
- URL: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/Ritsec%202021/Web/DababyWeb_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
