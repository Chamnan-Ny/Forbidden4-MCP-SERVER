# baby steganography

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9B15159AA04005E6`
> Repository: y011d4/defenit-ctf-2020-writeup
> Original path: forensic/baby_steganography/README.md
> Source: https://github.com/y011d4/defenit-ctf-2020-writeup/blob/b361c5fb0027fc9921fe7c1b5f7239579846c50f/forensic/baby_steganography/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

配布物である problem ファイルをバイナリエディタで読むと、前半部分に 0x00, 0x01 が並んでいる。8bytes ごとに区切って軽く手計算をしてみると、これらの値が ascii コードに対応していそう。なので、それらを読むコードを書いた。 <REDACTED_FLAG>

## Concept

配布物である problem ファイルをバイナリエディタで読むと、前半部分に 0x00, 0x01 が並んでいる。8bytes ごとに区切って軽く手計算をしてみると、これらの値が ascii コードに対応していそう。なので、それらを読むコードを書いた。 <REDACTED_FLAG>

## Objective

Reproduce the documented solution for baby steganography and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python

## Phases

### analysis: Writeup

配布物である problem ファイルをバイナリエディタで読むと、前半部分に 0x00, 0x01 が並んでいる。8bytes ごとに区切って軽く手計算をしてみると、これらの値が ascii コードに対応していそう。なので、それらを読むコードを書いた。 <REDACTED_FLAG>

```python
import wave
import struct

wav = wave.open("problem", mode="rb")
print(wav.getparams())

frame_bytes = bytearray(list(wav.readframes(wav.getnframes())))
print(frame_bytes[:100])

result = []
for i in range(100):
    buf = frame_bytes[i * 8 : (i + 1) * 8]
    buf = "".join([str(b) for b in buf])
    result.append(chr(int(buf, 2)))
print("".join(result))

wav.close()
```

## Source

- Repository: `y011d4/defenit-ctf-2020-writeup`
- Path: `forensic/baby_steganography/README.md`
- Commit: `b361c5fb0027fc9921fe7c1b5f7239579846c50f`
- URL: https://github.com/y011d4/defenit-ctf-2020-writeup/blob/b361c5fb0027fc9921fe7c1b5f7239579846c50f/forensic/baby_steganography/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
