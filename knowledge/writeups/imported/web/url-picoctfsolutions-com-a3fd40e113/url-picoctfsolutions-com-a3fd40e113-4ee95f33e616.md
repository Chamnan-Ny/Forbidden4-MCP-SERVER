# byp4ss3d picoMini by CMU-Africa Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22B0DB4FCA978E03`
> Repository: url/picoctfsolutions-com-a3fd40e113
> Original path: https://picoctfsolutions.com/picomini-by-cmu-africa-byp4ss3d
> Source: https://picoctfsolutions.com/picomini-by-cmu-africa-byp4ss3d
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Picoctfsolutions Com A 3 Fd 40 E 113
**Difficulty:** 

## Description

An identity verification portal accepts file uploads but blocks PHP files. Bypass the restriction to achieve remote code execution and read the flag. Setup Open the file upload portal. Prepare a webshell and a .htaccess configuration file.

## Concept

An identity verification portal accepts file uploads but blocks PHP files. Bypass the restriction to achieve remote code execution and read the flag. Setup Open the file upload portal. Prepare a webshell and a .htaccess configuration file.

## Objective

Reproduce the documented solution for byp4ss3d picoMini by CMU-Africa Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

sqlmap, curl, python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Attempt direct PHP upload (blocked)ObservationThe description says the portal blocks PHP files. The first thing to confirm is what the filter actually checks, so try a plain shell.php upload and read the error to see whether it is extension-based or content-based.Trying to upload shell.php is rejected by the extension filter. The server explicitly blocks .php files.Learn moreExtension-based upload fi

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-a3fd40e113`
- Path: `https://picoctfsolutions.com/picomini-by-cmu-africa-byp4ss3d`
- Commit: ``
- URL: https://picoctfsolutions.com/picomini-by-cmu-africa-byp4ss3d

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
