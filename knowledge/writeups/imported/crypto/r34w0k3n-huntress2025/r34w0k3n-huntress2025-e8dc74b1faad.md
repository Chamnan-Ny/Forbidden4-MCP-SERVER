# 04 Cover All Your Bases

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5F33B71F63E6CCC`
> Repository: r34w0k3n/huntress2025
> Original path: Challenges/Day 01/04 - Cover All Your Bases.md
> Source: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2001/04%20-%20Cover%20All%20Your%20Bases.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Huntress 2025
**Difficulty:** 

## Description

Category: Warmups Author: John Hammond Ten different sets of encoded data for ten different flags. 01 - Binary Flag: <REDACTED_FLAG> 02 - Base-8 Flag: <REDACTED_FLAG> 03 - Base-10 Flag: <REDACTED_FLAG> 04 - Base-16 Flag: <REDACTED_FLAG> 05 - Base-32 The line breaks invalidate the padding. Flag: <REDACTED_FLAG> 06 - Base-45 I couldn't find a reliable Python example for decoding this without jumping through hoops, so I switched to CyberChef&input=SzE5WCBDU1VFV1FFMjRFQldFMy9ESzg0OFVBSUVDVjQ0SEVDTjM0SEVDRFpDMFI2MVE1NyVFICBDSDQ0TS1EU0NBQjQ0VjNFNiRDRTQ0MDQKRVEzNENZQThUOEQzRDNXRTVVRC1NOCorQVBSOElOODVMRVJFRE9FRElFQzYkQ0kkNSpDOVQ0NExRRS5PRU9DQ0okREg4RlgzRUs0NDckQzcKV0U0TEUxUTVBVkNEM0RMV0UxUTVDRUNSVEMtUUVDJEQqM0VCUEVVMzRTVUUqVkQlM0UuT0VLRkUqRURJUURBNDQ4JUVDNDRaIENWM0U2JEMKQjQ0VFZEQ0VD

## Concept

Category: Warmups Author: John Hammond Ten different sets of encoded data for ten different flags. 01 - Binary Flag: <REDACTED_FLAG> 02 - Base-8 Flag: <REDACTED_FLAG> 03 - Base-10 Flag: <REDACTED_FLAG> 04 - Base-16 Flag: <REDACTED_FLAG> 05 - Base-32 The line breaks invalidate the padding. Flag: <REDACTED_FLAG> 06 - Base-45 I couldn't find a reliable Python example for decoding this without jumping through hoops, so I switched to CyberChef&input=SzE5WCBDU1VFV1FFMjRFQldFMy9ESzg0OFVBSUVDVjQ0SEVDTjM0SEVDRFpDMFI2MVE1NyVFICBDSDQ0TS1EU0NBQjQ0VjNFNiRDRTQ0MDQKRVEzNENZQThUOEQzRDNXRTVVRC1NOCorQVBSOElOODVMRVJFRE9FRElFQzYkQ0kkNSpDOVQ0NExRRS5PRU9DQ0okREg4RlgzRUs0NDckQzcKV0U0TEUxUTVBVkNEM0RMV0UxUTVDRUNSVEMtUUVDJEQqM0VCUEVVMzRTVUUqVkQlM0UuT0VLRkUqRURJUURBNDQ4JUVDNDRaIENWM0U2JEMKQjQ0VFZEQ0VD

## Objective

Reproduce the documented solution for 04 Cover All Your Bases and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, john, cyberchef

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Uncover the appropriate plaintext and submit the flags below! Do you know what all these ones and zeros mean?

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
01000111 01110010 01100101 01100001 01110100 00100000 01110111 01101111 01110010 01101011 00100001 
00100000 01010100 01101000 01100001 01110100 00100000 01110111 01100001 01110011 00100000 01000010 
01100001 01110011 01100101 00100000 00110010 00101100 00100000 01100010 01100101 01110100 01110100 
01100101 01110010 00100000 01101011 01101110 01101111 01110111 01101110 00100000 01100001 01110011 
00100000 01100010 01101001 01101110 01100001 01110010 01111001 00101110 00100000 01001001 01110100 
00100000 01101111 01101110 01101100 01111001 00100000 01110101 01110011 01100101 01110011 00100000 
01110100 01110111 01101111 00100000 01110011 01111001 01101101 01100010 01101111 01101100 01110011 
00111010 00100000 00110000 00100000 01100001 01101110 01100100 00100000 00110001 00101100 00100000 
01110111 01101000 01101001 01100011 01101000 00100000 01101101 01100001 01101011 01100101 01110011 
00100000 01101001 01110100 00100000 01100101 01100001 01110011 01111001 00100000 01110100 01101111 
00100000 01110011 01110000 01101111 01110100 00101110 00100000 01000001 01101110 01111001 01110111 
01100001 01111001 00101100 00100000 01101000 01100101 01110010 01100101 00100111 01110011 00100000

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
>>> print("".join([chr(int(o,2)) for o in flag.split(" ")]))
Great work! That was Base 2, better known as binary. It only uses two symbols: 0 and 1, which makes it easy to spot. Anyway, here's your flag: <REDACTED_FLAG>

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Hmmm, a group of triplets, it looks like. Can you find out what they are trying to say?

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
116 151 143 145 154 171 040 144 157 156 145 041 040 124 150 141 164 040 167 141 163 040 102 141 163 
145 040 070 054 040 157 162 040 157 143 164 141 154 056 040 111 164 040 165 163 145 163 040 144 151 
147 151 164 163 040 060 055 067 054 040 141 156 144 040 157 146 164 145 156 040 163 150 157 167 163 
040 165 160 040 151 156 040 146 151 154 145 040 160 145 162 155 151 163 163 151 157 156 163 040 157 
156 040 114 151 156 165 170 056 040 123 160 157 164 040 151 164 040 167 150 145 156 040 156 165 155 
142 145 162 163 040 150 141 166 145 040 154 145 141 144 151 156 147 040 060 163 056 040 110 145 162 
145 047 163 040 171 157 165 162 040 146 154 141 147 072 040 146 154 141 147 173 146 145 065 070 060 
145 060 065 145 065 062 067 146 062 060 064 062 061 062 071 060 066 060 065 070 060 071 143 141 145 
143 071 175

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
>>> print("".join([chr(int(o,8)) for o in flag.split(" ")]))
Nicely done! That was Base 8, or octal. It uses digits 0-7, and often shows up in file permissions on Linux. Spot it when numbers have leading 0s. Here's your flag: <REDACTED_FLAG>

## Source

- Repository: `r34w0k3n/huntress2025`
- Path: `Challenges/Day 01/04 - Cover All Your Bases.md`
- Commit: `e8395f3ac8eff608ab82671ec61d68ab1e0e9867`
- URL: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2001/04%20-%20Cover%20All%20Your%20Bases.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
