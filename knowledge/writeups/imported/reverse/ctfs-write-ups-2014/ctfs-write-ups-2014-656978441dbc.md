# tinyCTF 2014: tt3441810

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C5ABA5A2CE37AC4`
> Repository: ctfs/write-ups-2014
> Original path: tinyctf-2014/tt3441810/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/tt3441810/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Tinyctf 2014
**Difficulty:** 

## Description

Let’s extract the provided rev100.zip file: The extracted rev100 file looks like a hexdump: Let’s restore it back to its original form using xxd: Hmm, most of it is garbage, but there are ASCII characters that match the expected flag format <REDACTED_FLAG>

## Concept

Let’s extract the provided rev100.zip file: The extracted rev100 file looks like a hexdump: Let’s restore it back to its original form using xxd: Hmm, most of it is garbage, but there are ASCII characters that match the expected flag format <REDACTED_FLAG>

## Objective

Reproduce the documented solution for tinyCTF 2014: tt3441810 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file

## Phases

### analysis: Write-up

Let’s extract the provided rev100.zip file: The extracted rev100 file looks like a hexdump: Let’s restore it back to its original form using xxd: Hmm, most of it is garbage, but there are ASCII characters that match the expected flag format <REDACTED_FLAG>

```bash
unzip rev100.zip
Archive:  rev100.zip
  inflating: rev100
```

### analysis: Write-up (command 2)

Let’s extract the provided rev100.zip file: The extracted rev100 file looks like a hexdump: Let’s restore it back to its original form using xxd: Hmm, most of it is garbage, but there are ASCII characters that match the expected flag format <REDACTED_FLAG>

```bash
file rev100
rev100: ASCII text, with CRLF line terminators

cat rev100
00400080  68 66 6C 00 00 48 BF 01  00 00 00 00 00 00 00 48
00400090  8D 34 24 48 BA 02 00 00  00 00 00 00 00 48 B8 01
004000A0  00 00 00 00 00 00 00 0F  05 68 61 67 00 00 48 BF
004000B0  01 00 00 00 00 00 00 00  48 8D 34 24 48 BA 02 00
004000C0  00 00 00 00 00 00 48 B8  01 00 00 00 00 00 00 00
004000D0  0F 05 68 7B 70 00 00 48  BF 01 00 00 00 00 00 00
004000E0  00 48 8D 34 24 48 BA 02  00 00 00 00 00 00 00 48
004000F0  B8 01 00 00 00 00 00 00  00 0F 05 68 6F 70 00 00
00400100  48 BF 01 00 00 00 00 00  00 00 48 8D 34 24 48 BA
00400110  02 00 00 00 00 00 00 00  48 B8 01 00 00 00 00 00
00400120  00 00 0F 05 68 70 6F 00  00 48 BF 01 00 00 00 00
00400130  00 00 00 48 8D 34 24 48  BA 02 00 00 00 00 00 00
00400140  00 48 B8 01 00 00 00 00  00 00 00 0F 05 68 70 72
00400150  00 00 48 BF 01 00 00 00  00 00 00 00 48 8D 34 24
00400160  48 BA 02 00 00 00 00 00  00 00 48 B8 01 00 00 00
00400170  00 00 00 00 0F 05 68 65  74 00 00 48 BF 01 00 00
00400180  00 00 00 00 00 48 8D 34  24 48 BA 02 00 00 00 00
00400190  00 00 00 48 B8 01 00 00  00 00 00 00 00 0F 05 68
004001A0  7D 0A 00 00 48 BF 01 00  00 00 00 00 00 00 48 8D
004001B0  34 24 48 BA 02 00 00 00  00 00 00 00 48 B8 01 00
004001C0  00 00 00 00 00 00 0F 05  48 31 FF 48 B8 3C 00 00
004001D0  00 00 00 00 00 0F 05
```

### analysis: Write-up (command 3)

Let’s extract the provided rev100.zip file: The extracted rev100 file looks like a hexdump: Let’s restore it back to its original form using xxd: Hmm, most of it is garbage, but there are ASCII characters that match the expected flag format <REDACTED_FLAG>

```bash
xxd -r -p rev100
@�hflH�H@��4$H�H�@�hagH�@�H�4$H�@�H�@�h{pH�@�H�4$H�H@�hop@H�H�4$H�@H�@ hpoH�@0H�4$H�@@H�hpr@PH�H�4$@`H�H�@phetH�@�H�4$H�@�H�h@�}
H�H�@�4$H�H�@�H1�H�<@�
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `tinyctf-2014/tt3441810/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/tt3441810/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
