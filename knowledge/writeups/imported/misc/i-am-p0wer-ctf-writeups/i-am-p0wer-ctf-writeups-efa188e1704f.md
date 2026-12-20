# Tokenizer Off By One

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E9E98113C2683B2B`
> Repository: I-am-p0wer/CTF-Writeups
> Original path: 0xV0IDCTF/Tokenizer_Off By_One/README.md
> Source: https://github.com/I-am-p0wer/CTF-Writeups/blob/d57a6c7da6af93620fc81a6a5864ab8310906225/0xV0IDCTF/Tokenizer_Off%20By_One/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 0 XV 0 IDCTF
**Difficulty:** 

## Description

A synthetic tokenizer was exported for humans. That was the bug.

## Concept

A synthetic tokenizer was exported for humans. That was the bug.

## Objective

Reproduce the documented solution for Tokenizer Off By One and recover the flag.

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
vocab_zero_indexed = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', '_', '{', '}']
 
generated_token_ids =[1, 60, 32, 51, 45, 40, 64, 44, 57, 49, 37, 50, 55, 63, 55, 56, 37, 54, 56, 63, 37, 56, 63, 51, 50, 41, 63, 49, 51, 40, 41, 48, 55, 63, 40, 51, 63, 50, 51, 56, 65]

result = ''
for i in generated_token_ids:
	result += vocab_zero_indexed[i-1]

print(result)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `I-am-p0wer/CTF-Writeups`
- Path: `0xV0IDCTF/Tokenizer_Off By_One/README.md`
- Commit: `d57a6c7da6af93620fc81a6a5864ab8310906225`
- URL: https://github.com/I-am-p0wer/CTF-Writeups/blob/d57a6c7da6af93620fc81a6a5864ab8310906225/0xV0IDCTF/Tokenizer_Off%20By_One/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
