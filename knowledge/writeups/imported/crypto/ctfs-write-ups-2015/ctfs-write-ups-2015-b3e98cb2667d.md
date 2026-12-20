# nullcon HackIM 2015: Crypto Question 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-41E59AB54A7B6FB6`
> Repository: ctfs/write-ups-2015
> Original path: nullcon-hackim-2015/crypto-2/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/nullcon-hackim-2015/crypto-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Nullcon Hackim 2015
**Difficulty:** 

## Description

by jagotu First thing we'll notice is that the distribution of the numbers is very uneven: 1: 261 2: 202 3: 66 4: 31 5: 4 6: 19 7: 1 8: 0 9: 0 We can see that small numbers occur way more often than large ones. This hints that the message uses run-length encoding, most likely encoding the binary represantation of an string. As all ASCII chars begin with a 0, we know that we should start by zeros. Every number of the message corresponds to the number of repetitions of 0 or 1. Sample python code: When the output is interpreted in ASCII, we get the resulting message: Dear Bob, Our codeword may have been compromised by Eve, so please note and use the new code: 4674107e353af23dec1e471415bbd923. T

## Concept

by jagotu First thing we'll notice is that the distribution of the numbers is very uneven: 1: 261 2: 202 3: 66 4: 31 5: 4 6: 19 7: 1 8: 0 9: 0 We can see that small numbers occur way more often than large ones. This hints that the message uses run-length encoding, most likely encoding the binary represantation of an string. As all ASCII chars begin with a 0, we know that we should start by zeros. Every number of the message corresponds to the number of repetitions of 0 or 1. Sample python code: When the output is interpreted in ASCII, we get the resulting message: Dear Bob, Our codeword may have been compromised by Eve, so please note and use the new code: 4674107e353af23dec1e471415bbd923. T

## Objective

Reproduce the documented solution for nullcon HackIM 2015: Crypto Question 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python

## Phases

### analysis: Write-up

by jagotu First thing we'll notice is that the distribution of the numbers is very uneven: 1: 261 2: 202 3: 66 4: 31 5: 4 6: 19 7: 1 8: 0 9: 0 We can see that small numbers occur way more often than large ones. This hints that the message uses run-length encoding, most likely encoding the binary represantation of an string. As all ASCII chars begin with a 0, we know that we should start by zeros. Every number of the message corresponds to the number of repetitions of 0 or 1. Sample python code:

```python
import sys
input = "113132...1"

c = 0
for i in range(len(input)):
    sys.stdout.write(str(c) * int(input[i]))
    c = 1 - c
```

**Expected:** output is interpreted in ASCII, we get the resulting message: Dear Bob, Our codeword may have been compromised by Eve, so please note and use the new code: 4674107e353af23dec1e471415bbd923.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `nullcon-hackim-2015/crypto-2/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/nullcon-hackim-2015/crypto-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
