# qr generator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2A6AF0C716B29C6C`
> Repository: y011d4/defenit-ctf-2020-writeup
> Original path: misc/qr_generator/README.md
> Source: https://github.com/y011d4/defenit-ctf-2020-writeup/blob/b361c5fb0027fc9921fe7c1b5f7239579846c50f/misc/qr_generator/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

0, 1 で QR コードを表した文字列が渡される (100個) ので、それをデコードして文字列を返す問題。スクリプトを書いた。 (地味に0と1が思ったのと逆だったのと、QRコードの画像を生成したときに周囲に白背景を作らないとうまく読み取れないところにハマった) <REDACTED_FLAG>

## Concept

0, 1 で QR コードを表した文字列が渡される (100個) ので、それをデコードして文字列を返す問題。スクリプトを書いた。 (地味に0と1が思ったのと逆だったのと、QRコードの画像を生成したときに周囲に白背景を作らないとうまく読み取れないところにハマった) <REDACTED_FLAG>

## Objective

Reproduce the documented solution for qr generator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python, pwntools

## Phases

### analysis: Writeup

0, 1 で QR コードを表した文字列が渡される (100個) ので、それをデコードして文字列を返す問題。スクリプトを書いた。 (地味に0と1が思ったのと逆だったのと、QRコードの画像を生成したときに周囲に白背景を作らないとうまく読み取れないところにハマった) <REDACTED_FLAG>

```python
import numpy as np
from PIL import Image
from pwn import *
from pyzbar.pyzbar import decode

context.log_level = "DEBUG"
r = remote("qr-generator.ctf.defenit.kr", 9000)

r.sendlineafter("What is your Hero's name? ", "hoge")

for _ in range(100):
    r.recvuntil("\n")
    qr = r.recvuntil("\n\n")
    qr = np.array(qr.split()).astype(bool)
    qr = qr.reshape(int(np.sqrt(len(qr))), -1)
    qr = np.pad(qr, (1, 1), "constant")
    qr = 1 - qr
    print(qr)
    img = Image.fromarray(qr.astype(bool))
    data = decode(img)
    print(data[0].data)
    r.sendlineafter(">> ", data[0].data)
r.recvall()
```

## Source

- Repository: `y011d4/defenit-ctf-2020-writeup`
- Path: `misc/qr_generator/README.md`
- Commit: `b361c5fb0027fc9921fe7c1b5f7239579846c50f`
- URL: https://github.com/y011d4/defenit-ctf-2020-writeup/blob/b361c5fb0027fc9921fe7c1b5f7239579846c50f/misc/qr_generator/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
