# Apriti sesamo picoCTF 2025 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6806EBA7D4DA0B7F`
> Repository: url/picoctfsolutions-com-93c36e155a
> Original path: https://picoctfsolutions.com/picoctf-2025-apriti-sesamo
> Source: https://picoctfsolutions.com/picoctf-2025-apriti-sesamo
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

ABC Bank's "impossible" login hides a PHP backup. The source shows it hashes username and password with SHA1 and returns the flag when the hashes match but the raw values differ. PHP's sha1() returns null (not a string) when passed an array, and null === null, so passing arrays for both fields bypasses the check. Setup Web Append ~ to impossibleLogin.php (Emacs backup convention) to recover the actual PHP source. Decode the Base64 constants in the source to learn the POST parameter names (username, pwd) and the SHA1-equality check. Use Burp Suite (or curl) to intercept the login POST and change username and pwd from strings to arrays. bash bash bash

## Concept

ABC Bank's "impossible" login hides a PHP backup. The source shows it hashes username and password with SHA1 and returns the flag when the hashes match but the raw values differ. PHP's sha1() returns null (not a string) when passed an array, and null === null, so passing arrays for both fields bypasses the check. Setup Web Append ~ to impossibleLogin.php (Emacs backup convention) to recover the actual PHP source. Decode the Base64 constants in the source to learn the POST parameter names (username, pwd) and the SHA1-equality check. Use Burp Suite (or curl) to intercept the login POST and change username and pwd from strings to arrays. bash bash bash

## Objective

Reproduce the documented solution for Apriti sesamo picoCTF 2025 Solution and recover the flag.

## Prerequisites

- Reverse Shell GeneratorGenerate reverse shell payloads (bash, nc, python, perl, ruby, php, node, powershell) and matching listeners. Set host and port once, copy any variant.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

burpsuite, sqlmap, curl, netcat, python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Recover the backupObservationThe challenge dangles an impossible login and hidden PHP source. Editors leave backup files behind, so try the filename with a tilde appended.Emacs creates backup files by appending a tilde to the filename. Browse impossibleLogin.php~ to download the real PHP source. Decode the Base64 constants inside: they reveal the POST field names username and pwd, and the comparison

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-93c36e155a`
- Path: `https://picoctfsolutions.com/picoctf-2025-apriti-sesamo`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-apriti-sesamo

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
