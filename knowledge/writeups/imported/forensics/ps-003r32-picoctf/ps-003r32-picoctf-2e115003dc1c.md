# Enhance!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B550AE51CAD1D1C`
> Repository: PS-003R32/picoCTF
> Original path: picoCTF-2022/Forensics/Enhance!.md
> Source: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2022/Forensics/Enhance!.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Description Download this image file and find the flag. Download image file. In this medium level challenge theres a SVG file if you use the file command on drawing.flag.txt and we need to find the flag. to find any string such as the flag format picoCTF we have tools such as the strings tool that prints printable characters and other tools such as hexedit which allows to edit file content in hexadecimal format. To grep the flag we will use some delimiters to filter out our flag. now we will truncate the other parts of the string, to filter out our flag. With the cut operation we need to specify feild as you can see below. Flag: <REDACTED_FLAG>

## Concept

Description Download this image file and find the flag. Download image file. In this medium level challenge theres a SVG file if you use the file command on drawing.flag.txt and we need to find the flag. to find any string such as the flag format picoCTF we have tools such as the strings tool that prints printable characters and other tools such as hexedit which allows to edit file content in hexadecimal format. To grep the flag we will use some delimiters to filter out our flag. now we will truncate the other parts of the string, to filter out our flag. With the cut operation we need to specify feild as you can see below. Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Enhance! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

strings, file, exiftool

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
exiftool drawing.flag.svg
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
hexedit drawing.flag.txt
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
strings drawing.flag.txt
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
strings drawing.flag.svg| grep "</tspan"
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
strings drawing.flag.svg| grep "" -f2 | cut -d "<" -f1
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
strings drawing.flag.svg| grep "" -f2 | cut -d "<" -f1 | tr -d "\n" | tr -d " "
```

## Source

- Repository: `PS-003R32/picoCTF`
- Path: `picoCTF-2022/Forensics/Enhance!.md`
- Commit: `bcaf80b370d938d63f2b924f648d681ce5fd96da`
- URL: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2022/Forensics/Enhance!.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
