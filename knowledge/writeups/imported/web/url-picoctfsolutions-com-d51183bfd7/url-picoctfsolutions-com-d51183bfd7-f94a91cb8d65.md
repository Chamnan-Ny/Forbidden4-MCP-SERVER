# extensions picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-597E72A18EF5F4A6`
> Repository: url/picoctfsolutions-com-d51183bfd7
> Original path: https://picoctfsolutions.com/picoctf-2019-extensions
> Source: https://picoctfsolutions.com/picoctf-2019-extensions
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** picoCTF
**Difficulty:** 

## Description

This is a really weird text file TXT? Can you find the flag? Download flag.txt. Setup Download flag.txt from the challenge page.

## Concept

This is a really weird text file TXT? Can you find the flag? Download flag.txt. Setup Download flag.txt from the challenge page.

## Objective

Reproduce the documented solution for extensions picoCTF 2019 Solution and recover the flag.

## Prerequisites

- File Magic IdentifierIdentify file types from magic numbers. Paste hex bytes or drop a file to detect PNG, JPEG, ZIP, PDF, ELF, PCAP, SQLite, and dozens of other formats.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, binwalk, foremost

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Check the true file typeObservationThe challenge calls flag.txt a 'really weird text file'. That hints the extension is lying about the format, so run the file command to read the magic bytes and see what it actually is.The file command reads the magic bytes at the start of a file to determine its actual format, ignoring the extension. Running it on flag.txt reveals it is actually a PNG image, not a

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-d51183bfd7`
- Path: `https://picoctfsolutions.com/picoctf-2019-extensions`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-extensions

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
