# CTF Misc - Encodings & Media - base65536 CJK Unicode Binary Encoding (IceCTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FF98F3CA6B5A6F6`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/encodings.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings.md#base65536-cjk-unicode-binary-encoding-icectf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A blob that looks like a wall of Chinese characters (CJK Unified Ideographs) is actually a base65536 encoding: each character carries two bytes of data, mapping 0x0000..0xFFFF to a picked subset of 65,536 Unicode codepoints. Detect by file reporting "Unicode text, UTF-8" with mostly CJK codepoints; decode with the base65536 npm package or the Python port.

## Concept

Apply the documented base65536 CJK Unicode Binary Encoding (IceCTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented base65536 CJK Unicode Binary Encoding (IceCTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A blob that looks like a wall of Chinese characters (CJK Unified Ideographs) is actually a base65536 encoding: each character carries two bytes of data, mapping 0x0000..0xFFFF to a
- base65536 CJK Unicode Binary Encoding (IceCTF 2018)

## Tools

python, file

## Phases

### analysis: Recognize base65536 CJK Unicode Binary Encoding (IceCTF 2018)

A blob that looks like a wall of Chinese characters (CJK Unified Ideographs) is actually a base65536 encoding: each character carries two bytes of data, mapping 0x0000..0xFFFF to a picked subset of 65,536 Unicode codepoints. Detect by file reporting "Unicode text, UTF-8" with mostly CJK codepoints; decode with the base65536 npm package or the Python port.

### exploitation: base65536 CJK Unicode Binary Encoding (IceCTF 2018)

Apply the documented base65536 cjk unicode binary encoding (icectf 2018) technique with challenge-specific parameters and inspect the result.

```bash
# Node.js / npm path
npm install -g base65536
echo -n "宝䀈䀋..." | base65536 --decode > out.bin

# Python port
pip install base65536
python3 -  out.bin

file out.bin
# common outcome: "Zip archive data" or "ELF 64-bit"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/encodings.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings.md#base65536-cjk-unicode-binary-encoding-icectf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
