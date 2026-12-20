# Between The Lines

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-979E5E77509E57BB`
> Repository: I-am-p0wer/CTF-Writeups
> Original path: 0xV0IDCTF/Between_The_Lines/README.md
> Source: https://github.com/I-am-p0wer/CTF-Writeups/blob/d57a6c7da6af93620fc81a6a5864ab8310906225/0xV0IDCTF/Between_The_Lines/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 0 XV 0 IDCTF
**Difficulty:** 

## Description

An old poet left this manuscript on a dead drop server. Our forensic team says it looks like a normal poem. But something feels off about the spacing. Read carefully — not the words, but the gaps between them. Flagformt : 0xV0ID

## Concept

An old poet left this manuscript on a dead drop server. Our forensic team says it looks like a normal poem. But something feels off about the spacing. Read carefully — not the words, but the gaps between them. Flagformt : 0xV0ID

## Objective

Reproduce the documented solution for Between The Lines and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def decode_whitespace(filename):
    with open(filename, "rb") as f:
        lines = f.readlines()

    binary_str = ""
    for line in lines:
        # 改行コード（\r, \n）を除外した末尾の空白バイトを取得
        line = line.rstrip(b"\r\n")
        ws = bytearray()
        for b in reversed(line):
            if b in (0x20, 0x09):  # Space(0x20), Tab(0x09)
                ws.insert(0, b)
            else:
                break

        # スペース -> '0', タブ -> '1'
        binary_str += "".join("0" if b == 0x20 else "1" for b in ws)

    # 8ビット単位でASCIIコードに変換
    flag = ""
    for i in range(0, len(binary_str) - (len(binary_str) % 8), 8):
        byte_bits = binary_str[i : i + 8]
        flag += chr(int(byte_bits, 2))

    return flag

print(decode_whitespace("poem.txt"))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `I-am-p0wer/CTF-Writeups`
- Path: `0xV0IDCTF/Between_The_Lines/README.md`
- Commit: `d57a6c7da6af93620fc81a6a5864ab8310906225`
- URL: https://github.com/I-am-p0wer/CTF-Writeups/blob/d57a6c7da6af93620fc81a6a5864ab8310906225/0xV0IDCTF/Between_The_Lines/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
