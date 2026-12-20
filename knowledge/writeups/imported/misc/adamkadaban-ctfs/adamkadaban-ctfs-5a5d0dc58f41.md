# ShellCode Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2A5E95D85DB9C999`
> Repository: Adamkadaban/CTFs
> Original path: 1.CTFs/ShadowCTF/misc/ShellCode-Analysis/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/ShadowCTF/misc/ShellCode-Analysis/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 1.CTFs
**Difficulty:** 

## Description

We can simply convert the hex values to text to get what is returned: The flag is <REDACTED_FLAG>

## Concept

We can simply convert the hex values to text to get what is returned: The flag is <REDACTED_FLAG>

## Objective

Reproduce the documented solution for ShellCode Analysis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
return (v10)(0, &v12, &v12, 0, v10 ^ 536861646F77, v10 ^ 0x4354467B,v10 ^ 0x7368654C4C, v10 ^ 0x2D416E616C79, v10 ^ 0x7369732D, v10 ^ 646F6E337D);
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python3
from Crypto.Util.number import *

hexVals = [0x536861646F77, 0x4354467B,0x7368654C4C, 0x2D416E616C79,0x7369732D, 0x646F6E337D]

s = b"".join([long_to_bytes(i) for i in hexVals]))

print(s.decode('UTF-8')
```

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `1.CTFs/ShadowCTF/misc/ShellCode-Analysis/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/ShadowCTF/misc/ShellCode-Analysis/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
