# Challenge 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D2E66552CA2B5A47`
> Repository: M0H3Y/ASCWG-Writeups
> Original path: crypto/challenge1.md
> Source: https://github.com/M0H3Y/ASCWG-Writeups/blob/1688981ef1b0c61e979baa254b37be86e4241ea3/crypto/challenge1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge Link Looking at the code we find that the flag is converted to an integer value and shifted 99998 bits to the left to give the last 200 decimal digits of the value. Let's convert the problem into equation: the prime factors of 10 is 2, 5 but φ(2)=1 will not affect so we choose 5 the equation will be: using Euler’s theorem, we find :

## Concept

Challenge Link Looking at the code we find that the flag is converted to an integer value and shifted 99998 bits to the left to give the last 200 decimal digits of the value. Let's convert the problem into equation: the prime factors of 10 is 2, 5 but φ(2)=1 will not affect so we choose 5 the equation will be: using Euler’s theorem, we find :

## Objective

Reproduce the documented solution for Challenge 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
c = flag⋅2^99998mod10^200

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
c=flag⋅2^99998mod5^200

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
(2^99998)^(−1)mod5^200=(2^99998)^(φ(5^200)−1)=(2^99998)^(5^200−5^199−1)

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
flag=c⋅(2^99998)^(−1)mod5^200

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
c = 46186384884704143502810449626149776675765629346197308004864280982758330594138478052711607866947764263543620513433238646216483214982856318892731845815726243647558073159634372394623630437969797570363392
mod = 5 ** 200
phi = 5 * 200 - 5 * 199 
inv = pow(pow(2, 99998, mod), phi - 1, mod) 
print(((c * inv) % mod).to_bytes(50, byteorder='big'))
```

## Source

- Repository: `M0H3Y/ASCWG-Writeups`
- Path: `crypto/challenge1.md`
- Commit: `1688981ef1b0c61e979baa254b37be86e4241ea3`
- URL: https://github.com/M0H3Y/ASCWG-Writeups/blob/1688981ef1b0c61e979baa254b37be86e4241ea3/crypto/challenge1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
