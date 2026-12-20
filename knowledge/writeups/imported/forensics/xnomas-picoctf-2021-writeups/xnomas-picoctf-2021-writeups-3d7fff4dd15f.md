# MacroHard WeakEdge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-288F4B2C782CC8EC`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: MacroHard_WeakEdge/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/MacroHard_WeakEdge/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Now, here's the thing. If you've done Weird File (writeup here) you already know that a PowerPoint file can be unzipped and it's contents looked through! Also, we have a big hint in the name of this challenge Macro. And to prove this, just run binwalk:

## Concept

Now, here's the thing. If you've done Weird File (writeup here) you already know that a PowerPoint file can be unzipped and it's contents looked through! Also, we have a big hint in the name of this challenge Macro. And to prove this, just run binwalk:

## Objective

Reproduce the documented solution for MacroHard WeakEdge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PowerPoint
- Flag

## Tools

strings, file, binwalk

## Phases

### analysis: PowerPoint

Now, here's the thing. If you've done Weird File (writeup here) you already know that a PowerPoint file can be unzipped and it's contents looked through! Also, we have a big hint in the name of this challenge Macro. And to prove this, just run binwalk:

Documented artifact:
root@kali:~/CTFs/Picoctf-2021/macrohard_weakedge-solved# binwalk Forensics\ is\ fun.pptm 

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             Zip archive data, at least v2.0 to extract, compressed size: 674, uncompressed size: 10660, name: [Content_Types].xml
1243          0x4DB           Zip archive data, at least v2.0 to extract, compressed size: 259, uncompressed size: 738, name: _rels/.rels
2063          0x80F           Zip archive data, at least v2.0 to extract, compressed size: 951, uncompressed size: 5197, name: ppt/presentation.xml
3064          0xBF8           Zip archive data, at least v2.0 to extract, compressed size: 189, uncompressed size: 311, name: ppt/slides/_rels/slide46.xml.rels
3316          0xCF4           Zip archive data, at least v2.0 to extract, compressed size: 688, uncompressed size: 1740, name: ppt/slides/slide1.xml
4055          0xFD7           Zip archive data, at least v2.0 to extract, compressed size: 657, uncompressed size: 1681, name: ppt/slides/slide2.xml
4763          0x129B          Zip archive data, at least v2.0 to extract, compressed size: 659

### flag_recovery: Flag

I just replaced the spaces with nothing in SublimeText. ZmxhZzogcGljb0NURntEMWRfdV9rbjB3X3BwdHNfcl96MXA1fQ looks even more like base64, doesn't it?

```bash
echo ZmxhZzogcGljb0NURntEMWRfdV9rbjB3X3BwdHNfcl96MXA1fQ | base64 -d
flag: <REDACTED_FLAG>base64: invalid input
```

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `MacroHard_WeakEdge/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/MacroHard_WeakEdge/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
