# 02 Net Support

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B1627C168A4BECDC`
> Repository: r34w0k3n/huntress2025
> Original path: Challenges/Day 23/02 - Net Support.md
> Source: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2023/02%20-%20Net%20Support.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Huntress 2025
**Difficulty:** 

## Description

Category: Malware Author: Ben Folland The challenge ZIP contained a UTF-encoded PowerShell script with a large byte array in the middle, which itself was another ZIP archive. The embedded ZIP file was mostly filled with junk. The flag could be found in the CLIENT32.ini file, base64 encoded. Flag: <REDACTED_FLAG> Files: extract.py extracted.zip netsupport.zip

## Concept

Category: Malware Author: Ben Folland The challenge ZIP contained a UTF-encoded PowerShell script with a large byte array in the middle, which itself was another ZIP archive. The embedded ZIP file was mostly filled with junk. The flag could be found in the CLIENT32.ini file, base64 encoded. Flag: <REDACTED_FLAG> Files: extract.py extracted.zip netsupport.zip

## Objective

Reproduce the documented solution for 02 Net Support and recover the flag.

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

```python
#!/usr/bin/env python3
import re

def main():
    data = open("netsupport", "r").read()
    data = re.findall(r"@\([0-9,]*\)", data)[0]
    data = data[2:-1]
    data = data.split(",")
    data = bytes([int(o) for o in data])

    with open("extracted.zip", "wb") as fout:
        fout.write(data)
        
if __name__ == "__main__":
    main()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
unzip -p extracted.zip | grep -ai flag | head -1
Flag=ZmxhZ3tiNmU1NGQwYTBhNWYyMjkyNTg5YzM4NTJmMTkzMDg5MX0NCg==

echo ZmxhZ3tiNmU1NGQwYTBhNWYyMjkyNTg5YzM4NTJmMTkzMDg5MX0NCg== | base64 -d
<REDACTED_FLAG>
```

## Source

- Repository: `r34w0k3n/huntress2025`
- Path: `Challenges/Day 23/02 - Net Support.md`
- Commit: `e8395f3ac8eff608ab82671ec61d68ab1e0e9867`
- URL: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2023/02%20-%20Net%20Support.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
