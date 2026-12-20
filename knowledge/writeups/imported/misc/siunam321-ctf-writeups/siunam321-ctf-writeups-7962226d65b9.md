# Banjo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E78B50854D73FF5`
> Repository: siunam321/CTF-Writeups
> Original path: NahamCon-EU-CTF-2022/Warmups/Banjo/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/NahamCon-EU-CTF-2022/Warmups/Banjo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** NahamCon EU CTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge difficulty: Easy

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge difficulty: Easy

## Objective

Reproduce the documented solution for Banjo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Find The Flag

## Tools

strings, file

## Phases

### analysis: Background

Author: @JohnHammond#6971 Oooh, that classic twang! The banjo is one of my favorite strings) instruments! Download the file below. Attachments:

**Expected:** ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/Banjo]
└─# file banjo.jpg 
banjo.jpg: JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, progressive, precision 8, 366x400, components 3

### flag_recovery: Find The Flag

As the challenge's background suggested, we need to use Linux command strings! Note: In here, I used strings command, then I piped (|) it, or I let the output of the strings command to the next command, which is grep. And grep -o flag is to find only match result, then -E flag is to use regular expression(regex) to find the flag. Found it! Flag: <REDACTED_FLAG>

Documented artifact:
┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/Banjo]
└─# strings banjo.jpg | grep -oE '<REDACTED_FLAG>'
<REDACTED_FLAG>

**Expected:** output of the strings command to the next command, which is grep.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `NahamCon-EU-CTF-2022/Warmups/Banjo/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/NahamCon-EU-CTF-2022/Warmups/Banjo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
