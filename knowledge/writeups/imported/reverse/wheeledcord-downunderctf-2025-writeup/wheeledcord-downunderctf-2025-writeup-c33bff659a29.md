# zeus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B4DBDE50EB53BA2`
> Repository: WheeledCord/DownUnderCTF-2025-Writeup
> Original path: zeus/WRITEUP.md
> Source: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/zeus/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

zeus ==== reverse engineering challenge, got a binary that wants some specific invocation downloaded the zeus binary and tried running it. just prints "The northern winds are silent..." when you run it normally. clearly wants some args. threw it in ghidra to see what's going on. the main function is pretty simple - it's checking for two command line arguments. first one needs to be "-invocation" and the second one needs to match some hardcoded string. looking at the decompiled code, it's expecting: argv[1] = "-invocation" argv[2] = "To Zeus Maimaktes, Zeus who comes when the north wind blows, we offer our praise, we make you welcome!" which is literally just the description from the challenge. should've tried that first i guess. that gives us "Zeus responds to your invocation!" and then decrypts some encrypted flag data using XOR with the key "Maimaktes1337". flag: <REDACTED_FLAG>

## Concept

zeus ==== reverse engineering challenge, got a binary that wants some specific invocation downloaded the zeus binary and tried running it. just prints "The northern winds are silent..." when you run it normally. clearly wants some args. threw it in ghidra to see what's going on. the main function is pretty simple - it's checking for two command line arguments. first one needs to be "-invocation" and the second one needs to match some hardcoded string. looking at the decompiled code, it's expecting: argv[1] = "-invocation" argv[2] = "To Zeus Maimaktes, Zeus who comes when the north wind blows, we offer our praise, we make you welcome!" which is literally just the description from the challenge. should've tried that first i guess. that gives us "Zeus responds to your invocation!" and then decrypts some encrypted flag data using XOR with the key "Maimaktes1337". flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for zeus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
./zeus
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
./zeus -invocation "To Zeus Maimaktes, Zeus who comes when the north wind blows, we offer our praise, we make you welcome!"
```

## Source

- Repository: `WheeledCord/DownUnderCTF-2025-Writeup`
- Path: `zeus/WRITEUP.md`
- Commit: `0b5d25fadda7a8e17ec3c153c3a66d22c721fab7`
- URL: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/zeus/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
