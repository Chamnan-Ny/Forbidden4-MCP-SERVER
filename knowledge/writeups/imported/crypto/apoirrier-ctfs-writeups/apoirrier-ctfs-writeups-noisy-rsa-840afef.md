# Noisy RSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8B352303BE0CB262`
> Repository: apoirrier/CTFs-writeups
> Original path: SharkyCTF2020/Crypto/Noisy-RSA.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Crypto/Noisy-RSA.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** SharkyCTF 2020
**Difficulty:** 

## Description

In this challenge the flag was encrypted with some randomly generated noise added. The goal was to retrieve the flag using number theory. We were given the following algorithm and its output:

## Concept

Reproduce the documented solution for Noisy RSA and recover the flag.

## Objective

Reproduce the documented solution for Noisy RSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, pycryptodome

## Phases

### exploitation: Solution

The solution is the following algorithm: The four loops might look intimidating, but the complexity was actually 60*60*30*30, pretty instantaneous. There are a few false positives but less than 1 in 10, I eliminated them by counting which character was discovered the most often for each ct_i. Flag:

```python
for car1 in all possible characters:
	for car2 in all possible characters:
		for ct_1 in ct:
			for ct_2 in ct different from ct_1:
				if g(car1, ct_1) - g(car2, ct_2) < ( 1 << (64 * 8 + 24) * 8^3  ):
					car1 is probably the character coded in ct_1
					car2 is probably the character coded in ct_2
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `SharkyCTF2020/Crypto/Noisy-RSA.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Crypto/Noisy-RSA.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
