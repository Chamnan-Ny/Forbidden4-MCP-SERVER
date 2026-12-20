# Server-side template injection in a sandboxed environment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4AE8E62EF4E2D55`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Server-Side-Template-Injection/SSTI-6/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Template-Injection/SSTI-6/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Server-side template injection in a sandboxed environment! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Server-side template injection in a sandboxed environment! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for Server-side template injection in a sandboxed environment and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

file

## Phases

### exploitation: Exploitation

Login as user content-manager: In previous labs, we found that we can edit product posts' template: Let's clean that up: Next, we need to know which template engine is using via triggering an error: It's using a template engine called FreeMarker, which is written in Java. Then, we can try to get code execution: Hmm... Instantiating freemarker.template.utility.Execute is not allowed in the template for security reasons. Looks like we're inside a sandbox, which will have a hard time to get code ex

**Fallback:** if you take a look at the error message, you'll find this: Failed at: #assign classloader = article.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Server-Side-Template-Injection/SSTI-6/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Template-Injection/SSTI-6/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
