# decode

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-887007F07660244D`
> Repository: korkeep/CTF
> Original path: level1/ROT128/decode.py
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/ROT128/decode.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF
**Difficulty:** 

## Description

암호화된 문자열을 읽음 2자리씩 잘라서 리스트로 나눔 (ex: ['80', '12', 'FF', ...]) 복호화 리스트 16진 문자열을 바이트로 변환 복호화된 내용을 저장

## Concept

암호화된 문자열을 읽음 2자리씩 잘라서 리스트로 나눔 (ex: ['80', '12', 'FF', ...]) 복호화 리스트 16진 문자열을 바이트로 변환 복호화된 내용을 저장

## Objective

Use the documented decode script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- decode
- miscellaneous

## Phases

### analysis: Review the documented script

암호화된 문자열을 읽음 2자리씩 잘라서 리스트로 나눔 (ex: ['80', '12', 'FF', ...]) 복호화 리스트 16진 문자열을 바이트로 변환 복호화된 내용을 저장

**Expected:** The script's inputs and assumptions match the target.

### exploitation: decode

Run the documented decode script with challenge-specific values.

```python
hex_list = [(hex(i)[2:].zfill(2).upper()) for i in range(256)]

# 암호화된 문자열을 읽음
with open('encfile', 'r', encoding='utf-8') as f:
    enc_data = f.read()

# 2자리씩 잘라서 리스트로 나눔 (ex: ['80', '12', 'FF', ...])
enc_list = [enc_data[i:i+2] for i in range(0, len(enc_data), 2)]

# 복호화 리스트
plain_list = []

for hex_b in enc_list:
    index = hex_list.index(hex_b)
    dec_index = (index - 128) % len(hex_list)
    plain_list.append(hex_list[dec_index])

# 16진 문자열을 바이트로 변환
plain_bytes = bytes([int(h, 16) for h in plain_list])

# 복호화된 내용을 저장
with open('decode.png', 'wb') as f:
    f.write(plain_bytes)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `korkeep/CTF`
- Path: `level1/ROT128/decode.py`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/ROT128/decode.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
