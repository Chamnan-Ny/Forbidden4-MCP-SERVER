# Only 4-Bit Depth?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8A4EC00997B232B`
> Repository: XDSEC/miniLCTF_2026
> Original path: Challenges/misc/Only_4-Bit_Depth/README.md
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/misc/Only_4-Bit_Depth/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

这里有一张 BMP，以及一个“文本转 BMP”的 blackbox。 当颜色分量不再连续，而是只取少量固定档位时，像素本身也能成为一种编码。

## Concept

这里有一张 BMP，以及一个“文本转 BMP”的 blackbox。 当颜色分量不再连续，而是只取少量固定档位时，像素本身也能成为一种编码。

## Objective

Reproduce the documented solution for Only 4-Bit Depth? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 启动方式

## Tools

docker

## Phases

### analysis: 启动方式

启动后访问：

```bash
docker compose up --build
```

**Expected:** http://127.0.0.1:8000

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `Challenges/misc/Only_4-Bit_Depth/README.md`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/misc/Only_4-Bit_Depth/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
