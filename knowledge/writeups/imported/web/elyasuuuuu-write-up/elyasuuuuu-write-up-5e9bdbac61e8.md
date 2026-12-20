# Elyasuuuuu's Portfolio — Official Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4CB6CBC656F25BD3`
> Repository: Elyasuuuuu/write-up
> Original path: TryHackMe/A Great Portfolio.md
> Source: https://github.com/Elyasuuuuu/write-up/blob/601933df3314a85d7fd873102befe0d8d300a458/TryHackMe/A%20Great%20Portfolio.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

This room simulates the opening phase of a web penetration test against a live link-in-bio portfolio. There is no AttackBox or target machine to deploy — everything runs in your browser against a real website. Your goal is to recover 11 flags in the format ELY{...} using standard recon techniques: viewing source code, checking common files, inspecting HTTP responses, using developer tools, and interacting with hidden features on the page. Brute-forcing directories or hammering the site with automated fuzzing is unnecessary. Think like an analyst doing careful, manual enumeration first.

## Concept

This room simulates the opening phase of a web penetration test against a live link-in-bio portfolio. There is no AttackBox or target machine to deploy — everything runs in your browser against a real website. Your goal is to recover 11 flags in the format ELY{...} using standard recon techniques: viewing source code, checking common files, inspecting HTTP responses, using developer tools, and interacting with hidden features on the page. Brute-forcing directories or hammering the site with automated fuzzing is unnecessary. Think like an analyst doing careful, manual enumeration first.

## Objective

Reproduce the documented solution for Elyasuuuuu's Portfolio — Official Write-up and recover the flag.

## Prerequisites

- A modern web browser (Firefox or Chrome recommended) Optional: curl, Burp Suite, or similar tools for HTTP inspection Basic familiarity with HTML, HTTP, and Linux shell commands

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon Methodology

## Tools

burpsuite, curl, strings, file

## Phases

### recon: Recon Methodology

A sensible order for this room: 1. Passive inspection — view source, read robots.txt, follow disallowed paths 2. HTTP analysis — check response headers, not just bodies 3. Client-side review — open DevTools and read what the frontend logs 4. Interactive discovery — find the hidden terminal and explore its filesystem 5. UI tricks — selection, clicks, and easter eggs in the page layout Each TryHackMe task maps to one flag. Work through them in order if you are new to web recon.

## Source

- Repository: `Elyasuuuuu/write-up`
- Path: `TryHackMe/A Great Portfolio.md`
- Commit: `601933df3314a85d7fd873102befe0d8d300a458`
- URL: https://github.com/Elyasuuuuu/write-up/blob/601933df3314a85d7fd873102befe0d8d300a458/TryHackMe/A%20Great%20Portfolio.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
