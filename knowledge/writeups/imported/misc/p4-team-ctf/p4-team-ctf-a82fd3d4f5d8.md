# JPEG File (Misc, 100p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB724CB6D271485E`
> Repository: p4-team/ctf
> Original path: 2017-12-09-seccon-quals/misc_jpeg/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-12-09-seccon-quals/misc_jpeg/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017 12 09 Seccon Quals
**Difficulty:** 

## Description

Public 2017 12 09 seccon quals write-up for JPEG File (Misc, 100p).

## Concept

Public 2017 12 09 seccon quals write-up for JPEG File (Misc, 100p).

## Objective

Reproduce the documented solution for JPEG File (Misc, 100p) and recover the flag.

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

**Expected:** It will be fixed if you change somewhere by 1 bit.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import codecs

def main():
    start_byte = 0
    stop_byte = 700
    with codecs.open("tktk.jpg", "rb") as input_file:
        data = input_file.read()
    for byte in range(start_byte, stop_byte):
        for bit in range(8):
            modified = chr(ord(data[byte]) ^ (1 << bit))
            output_data = data[:byte] + modified + data[byte + 1:]
            with codecs.open("res/" + str(byte) + "_" + str(bit) + ".jpg", "wb") as output_file:
                output_file.write(output_data)
main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-12-09-seccon-quals/misc_jpeg/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-12-09-seccon-quals/misc_jpeg/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
