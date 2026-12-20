# Matrix

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5AB3D462CC9F76C`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/Matrix/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/Matrix/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

"Not everything is where you expect. Welcome to the matrix!" The challenge presents a webpage with an image (matrix.png) and a cryptic hint. The secret isn't in the image itself — it's in the page's heavily obfuscated JavaScript.

## Concept

The script contains two integer arrays which, when converted with String.fromCharCode(), yield the two halves of the flag. Array 1 — _0xc7 (also used as an Icarus-Terminal-04 header value): Array 2 — _0x44 (assembled in a callback): The full flag is present client-side; the POST to /api/v1/auth_check with header Icarus-Terminal-04 is incidental.

## Objective

Reproduce the documented solution for Matrix and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Vulnerability found: secret in client-side JS
- 2. Vulnerability found: secret in client-side JS (command 2)
- 3. Extraction
- 3. Extraction (command 2)

## Tools

python, strings

## Phases

### analysis: 2. Vulnerability found: secret in client-side JS

The script contains two integer arrays which, when converted with String.fromCharCode(), yield the two halves of the flag. Array 1 — _0xc7 (also used as an Icarus-Terminal-04 header value): Array 2 — _0x44 (assembled in a callback): The full flag is present client-side; the POST to /api/v1/auth_check with header Icarus-Terminal-04 is incidental.

```js
var _0xc7 = [102,108,97,103,123,108,95,51,103,48,95,51,95];
// XOR 0x0 on each byte → String.fromCharCode → "<REDACTED_FLAG>"
```

### analysis: 2. Vulnerability found: secret in client-side JS (command 2)

The script contains two integer arrays which, when converted with String.fromCharCode(), yield the two halves of the flag. Array 1 — _0xc7 (also used as an Icarus-Terminal-04 header value): Array 2 — _0x44 (assembled in a callback): The full flag is present client-side; the POST to /api/v1/auth_check with header Icarus-Terminal-04 is incidental.

```js
var _0x44 = [0x5f,0x64,0x33,0x6c,0x6c,0x34,0x5f,0x73,0x31,0x63,0x75,0x72,0x33,0x7a,0x7a,0x34,0x7d];
// → "...}"
```

### exfiltration: 3. Extraction

Python script to extract the flag from the arrays automatically: Or directly in the browser console:

```python
part1_bytes = [102,108,97,103,123,108,95,51,103,48,95,51,95]
part2_bytes = [0x5f,0x64,0x33,0x6c,0x6c,0x34,0x5f,0x73,0x31,
               0x63,0x75,0x72,0x33,0x7a,0x7a,0x34,0x7d]

flag = ''.join(chr(b ^ 0x0) for b in part1_bytes + part2_bytes)
print(f"FLAG: {flag}")
```

### exfiltration: 3. Extraction (command 2)

Python script to extract the flag from the arrays automatically: Or directly in the browser console:

```js
var p1=[102,108,97,103,123,108,95,51,103,48,95,51,95];
var p2=[0x5f,0x64,0x33,0x6c,0x6c,0x34,0x5f,0x73,0x31,0x63,0x75,0x72,0x33,0x7a,0x7a,0x34,0x7d];
console.log([...p1,...p2].map(b=>String.fromCharCode(b)).join(''));
```

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/Matrix/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/Matrix/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
