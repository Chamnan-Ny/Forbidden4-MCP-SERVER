# n0s4n1ty 1 picoCTF 2025 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79CCFFA8FEFEBBFD`
> Repository: url/picoctfsolutions-com-60c0b626e2
> Original path: https://picoctfsolutions.com/picoctf-2025-n0s4n1ty-1
> Source: https://picoctfsolutions.com/picoctf-2025-n0s4n1ty-1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

The profile-picture upload endpoint accepts any file, drops it in /uploads, and serves it back. Upload a PHP web shell, browse to it, and use sudo to read /root/flag.txt. Setup Web Download phpbash.php (single-file, decade-tested PHP web shell - weevely is more featureful but staging it is overkill here). Upload it via the avatar form and note the returned path (e.g., uploads/phpbash.php). Browse to /uploads/phpbash.php to verify execution: an interactive terminal UI means PHP ran. If you see raw <?php source instead, the server isn't passing .php files to the interpreter and you'd need a different filename or extension. bash bash bash bash

## Concept

The profile-picture upload endpoint accepts any file, drops it in /uploads, and serves it back. Upload a PHP web shell, browse to it, and use sudo to read /root/flag.txt. Setup Web Download phpbash.php (single-file, decade-tested PHP web shell - weevely is more featureful but staging it is overkill here). Upload it via the avatar form and note the returned path (e.g., uploads/phpbash.php). Browse to /uploads/phpbash.php to verify execution: an interactive terminal UI means PHP ran. If you see raw <?php source instead, the server isn't passing .php files to the interpreter and you'd need a different filename or extension. bash bash bash bash

## Objective

Reproduce the documented solution for n0s4n1ty 1 picoCTF 2025 Solution and recover the flag.

## Prerequisites

- Reverse Shell GeneratorGenerate reverse shell payloads (bash, nc, python, perl, ruby, php, node, powershell) and matching listeners. Set host and port once, copy any variant.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

burpsuite, wget, netcat, python, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. Unrestricted file upload + NOPASSWD sudo is one of the most reliable RCE-to-root chains; the File Upload Exploitation guide walks through web-shell variants, extension bypasses, and the post-exploitation Linux recon worth running every time. The Burp Suite for picoCTF guide covers the Repeater workflow for editing the upload's filename and Content-Type on the wire when the browser will not let you. 1. Step 1G

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-60c0b626e2`
- Path: `https://picoctfsolutions.com/picoctf-2025-n0s4n1ty-1`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-n0s4n1ty-1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
