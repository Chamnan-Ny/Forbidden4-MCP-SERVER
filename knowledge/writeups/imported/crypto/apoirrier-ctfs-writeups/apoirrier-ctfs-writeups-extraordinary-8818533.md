# Extraordinary

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CC40AA73677EDFE`
> Repository: apoirrier/CTFs-writeups
> Original path: AUCTF2020/Cryptography/extraodinary.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Cryptography/extraodinary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** AUCTF 2020
**Difficulty:** 

## Description

On their way back from the market, Alice and Bob noticed a little device on the ground. Next to it was a piece of paper with what looked like a bunch of scrambled numbers on it. It looked completely random. They took it to the lost and found, but on their way they played with it a little bit (don't tell anyone!). The device was never picked up, so we get to play with it a little bit, too. Can you figure out how the device works? b'6\x1d\x0cT*\x12\x18V\x05\x13c1R\x07u#\x021Jq\x05\x02n\x03t%1\\\x04@V7P\\\x17aN' nc challenges.auctf.com 30030

## Concept

Reproduce the documented solution for Extraordinary and recover the flag.

## Objective

Reproduce the documented solution for Extraordinary and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

netcat, python

## Phases

### exploitation: Solution

On the sever, it lets us input a string then gives us an encoded string. If we give it auctf the return string is empty. If we input b, it returns \x01. From there we understand that the encryption is a XOR. To solve it I give as input a string of as, it gives me the encoded string all_a_encoded. I can then do a XOR between this string and as, character by character, which gives us the XOR key, <REDACTED_FLAG>'t us

```python
all_a_encoded = b'\x14\x02\x15\x07\x1a\x0fR\x17R3>\x13R4\x12R>\x18Q\x143>Q5\x11>YVS\x17\x02YXVS\x1c\x14\x02\x15\x07\x1a\x0fR\x17R3>\x13R4\x12R>\x18'

key = [chr(c^ord('a')) for c in all_a_encoded]
print(''.join(key))
```

**Expected:** gives us an encoded string.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AUCTF2020/Cryptography/extraodinary.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Cryptography/extraodinary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
