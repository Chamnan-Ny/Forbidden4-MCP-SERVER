# Web Tool - WFuzz

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2D74E1525EBCF21C`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/web-tool-wfuzz.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/web-tool-wfuzz.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Installed in Kali Github: https://github.com/xmendez/wfuzz

## Concept

Installed in Kali Github: https://github.com/xmendez/wfuzz

## Objective

Reproduce the documented solution for Web Tool - WFuzz and recover the flag.

## Prerequisites

- Install: pip install wfuzz

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Installation
- Encoders options
- Encoders options (command 2)
- Bruteforce Directory/RESTful bruteforce

## Tools

file, git

## Phases

### analysis: Installation

Installed in Kali Github: https://github.com/xmendez/wfuzz

```bash
pip install wfuzz
```

### analysis: Encoders options

In order to use an encoder, you have to indicate it in the "-w" or "-z" option. Examples:

```bash
wfuzz -e encoders #Prints the available encoders
#Examples: urlencode, md5, base64, hexlify, uri_hex, doble urlencode
```

### analysis: Encoders options (command 2)

In order to use an encoder, you have to indicate it in the "-w" or "-z" option. Examples:

```bash
-z file,/path/to/file,md5 #Will use a list inside the file, and will transform each value into its md5 hash before sending it
-w /path/to/file,base64 #Will use a list, and transform to base64
-z list,each-element-here,hexlify #Inline list and to hex before sending values
```

### exploitation: Bruteforce Directory/RESTful bruteforce

Arjun parameters wordlist

**Expected:** wfuzz -c -w /tmp/tmp/params.txt --hc 404 https://domain.com/api/FUZZ

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/web-tool-wfuzz.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/web-tool-wfuzz.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
