# 01 Trashcan

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1C13199780F6FDC3`
> Repository: r34w0k3n/huntress2025
> Original path: Challenges/Day 11/01 - Trashcan.md
> Source: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2011/01%20-%20Trashcan.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Huntress 2025
**Difficulty:** 

## Description

Category: Forensics Author: John Hammond The challenge ZIP contained 195 text files in Windows Recycle Bin $I and $R format. The $R files (where deleted data is normally stored) were all the same, containing the string When did I throw this out!?!?. That seemingly left nothing but the $I files. A quick Google search led me to this article about their structure. It quickly became apparent that each $I file had a different File Size field, with the values all falling within ASCII range. So I extracted these and ordered them based on their corresponding timestamps. This gave me an almost-flag that looked like this: Each character occurred exactly three times. I don't know why. Flag: <REDACTED_FLAG> Files: solve.py trashcan.zip

## Concept

Category: Forensics Author: John Hammond The challenge ZIP contained 195 text files in Windows Recycle Bin $I and $R format. The $R files (where deleted data is normally stored) were all the same, containing the string When did I throw this out!?!?. That seemingly left nothing but the $I files. A quick Google search led me to this article about their structure. It quickly became apparent that each $I file had a different File Size field, with the values all falling within ASCII range. So I extracted these and ordered them based on their corresponding timestamps. This gave me an almost-flag that looked like this: Each character occurred exactly three times. I don't know why. Flag: <REDACTED_FLAG> Files: solve.py trashcan.zip

## Objective

Reproduce the documented solution for 01 Trashcan and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file, john

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
<REDACTED_FLAG>}}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
#!/usr/bin/env python3
import glob
import struct

def main():
    files = glob.glob("$I*.txt")

    test = []

    for item in files:
        data = open(item, "rb").read()
        data = struct.unpack("<QQQL", data[:28])
        test.append([data[2], data[1]])
        
    test = list(sorted(test))
    flag = ""

    for n in range(0, len(test), 3):
        flag += chr(test[n][1])
        
    print(flag.strip())

if __name__ == "__main__":
    main()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
python solve.py
<REDACTED_FLAG>
```

## Source

- Repository: `r34w0k3n/huntress2025`
- Path: `Challenges/Day 11/01 - Trashcan.md`
- Commit: `e8395f3ac8eff608ab82671ec61d68ab1e0e9867`
- URL: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2011/01%20-%20Trashcan.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
