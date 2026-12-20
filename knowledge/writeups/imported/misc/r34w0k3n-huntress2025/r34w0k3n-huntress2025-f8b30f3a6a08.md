# extract

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3E64C4A16FC57C9C`
> Repository: r34w0k3n/huntress2025
> Original path: Challenges/Day 25/files/01 - My Hawaii Vacation/extract.py
> Source: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2025/files/01%20-%20My%20Hawaii%20Vacation/extract.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Huntress 2025
**Difficulty:** 

## Description

!/usr/bin/env python3 # Include __K, __T, __P and __D in the output. # Include all __D(string_here, __K) calls in the output.

## Concept

!/usr/bin/env python3 # Include __K, __T, __P and __D in the output. # Include all __D(string_here, __K) calls in the output.

## Objective

Use the documented extract script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- extract
- miscellaneous
- Python

## Tools

python

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 # Include __K, __T, __P and __D in the output. # Include all __D(string_here, __K) calls in the output.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: extract

Run the documented extract script with challenge-specific values.

```python
#!/usr/bin/env python3
import re

def main():
    data = open("sample.lua").read()

    with open("decode.lua", "w") as fout:
        # Include __K, __T, __P and __D in the output.
        fout.write("\n".join(data.split("\n")[25:137]) + "\n")

        # Include all __D(string_here, __K) calls in the output.
        for item in re.findall(r"__D\(\"[^\"]+?\", __K\)", data):
            fout.write("print(%s);\n" % item)
    
if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `r34w0k3n/huntress2025`
- Path: `Challenges/Day 25/files/01 - My Hawaii Vacation/extract.py`
- Commit: `e8395f3ac8eff608ab82671ec61d68ab1e0e9867`
- URL: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2025/files/01%20-%20My%20Hawaii%20Vacation/extract.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
