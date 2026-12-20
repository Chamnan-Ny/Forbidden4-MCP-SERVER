# Paper Cut (190 points, 42 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-64E0CAE760D87808`
> Repository: justcatthefish/ctf-writeups
> Original path: 2019-04-25-Angstrom2019/misc/paper_cut/Readme.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2019-04-25-Angstrom2019/misc/paper_cut/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2019 04 25 Angstrom 2019
**Difficulty:** 

## Description

Public 2019 04 25 angstrom 2019 write-up for Paper Cut (190 points, 42 solves).

## Concept

Public 2019 04 25 angstrom 2019 write-up for Paper Cut (190 points, 42 solves).

## Objective

Reproduce the documented solution for Paper Cut (190 points, 42 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
%PDF-1.3
%Äåòåë§ó ÐÄÆ
4 0 obj
>
stream

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import re
import zlib
import sys

pdf = open("paper_cut.pdf", "rb").read()
stream = re.compile(rb'.*?FlateDecode.*?stream(.*?)endstream', re.S)

for s in stream.findall(pdf):
    s = s.strip(b'\r\n')
    dcmp = zlib.decompressobj()
    sys.stdout.buffer.write(dcmp.decompress(s))
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2019-04-25-Angstrom2019/misc/paper_cut/Readme.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2019-04-25-Angstrom2019/misc/paper_cut/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
