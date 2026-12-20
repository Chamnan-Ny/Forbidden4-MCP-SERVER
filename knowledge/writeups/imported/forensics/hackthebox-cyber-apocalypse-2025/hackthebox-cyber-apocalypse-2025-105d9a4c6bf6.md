# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5AABAEA0265494BA`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: forensics/Cave Expedition/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/forensics/Cave%20Expedition/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Cave Expedition 24th December 2024 Prepared By: Nauten Challenge Author(s): Nauten Difficulty: Medium

## Concept

Cave Expedition 24th December 2024 Prepared By: Nauten Challenge Author(s): Nauten Difficulty: Medium

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Familiarity with evtx file structure
- Proficiency in PowerShell scripting and troubleshooting
- Expertise in reverse-engineering obfuscated code, particularly custom encryption algorithms, to devise a functional decryption approach
- Analytical skills to dissect and understand the workflow and logic of a unknown application

## Tools

python, strings, file

## Phases

### analysis: Character substitution logic

The script includes character substitution tables, e90Vg and f12Vh, constructed as follows: e90Vg maps each alphanumeric character to the next character (cyclically) f12Vh reverses this mapping Focus on l34Vn function parameters: m56Vo: The byte array of the file's contents to be encrypted or decrypted n78Vp: The first key, converted into a byte array from its string form o90Vq: The second key, also converted into a byte array and related workflow: 1. Initialization: A new byte array p12Vr is in

**Expected:** # Banner print
$m78Vo = "LS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLQpZT1VSIEZJTEVTIEhBVkUgQkVFTiBFTkNSWVBURUQgQlkgQSBSQU5TT01XQVJFCiogV2hhdCBoYXBwZW5lZD8KTW9zdCBvZiB5b3VyIGZpbGVzIGFyZSBubyBsb25nZXIgYWNjZXNzaWJsZSBiZWNhdXNlIHRoZXkgaGF2ZSBiZWVuIGVuY3J5cHRlZC4gRG8gbm90IHdhc3RlIHlvdXIgdGltZSB0cnlpbmcgdG8gZmluZCBhIHdheSB0byBkZWNyeXB0IHRoZW07IGl0IGlzIGltcG9zc2libGUgd2l0aG91dCBvdXIgaGVscC4KKiBIb3cgdG8gcmVjb3ZlciBteSBmaWxlcz8KUmVjb3ZlcmluZyB5b3VyIGZpbGVzIGlzIDEwMCUgZ3VhcmFudGVlZCBpZiB5b3UgZm9sbG93IG91ciBpbnN0cnVjdGlvbnMuCiogSXMgdGhlcmUgYSBkZWFkbGluZT8KT2YgY291cnNlLCB0aGVyZSBpcy4gWW91IGhhdmUgdGVuIGRheXMgbGVmdC4gRG8gbm90IG1pc3MgdGhpcyBkZWFkbGluZS4KLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLQo="
# Base64 decode
function n90Vp {
     [System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String($m78Vo))
}

# Return

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `forensics/Cave Expedition/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/forensics/Cave%20Expedition/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
