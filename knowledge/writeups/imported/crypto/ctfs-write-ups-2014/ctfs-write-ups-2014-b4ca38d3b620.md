# tinyCTF 2014: WTC RSA BBQ

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7CAB9BBED56D14B0`
> Repository: ctfs/write-ups-2014
> Original path: tinyctf-2014/wtc-rsa-bbq/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/wtc-rsa-bbq/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Tinyctf 2014
**Difficulty:** 

## Description

Let’s extract the provided cry200.zip file: The extracted cry200 file is another ZIP file: So let’s extract it as well: This is an RSA task, so let’s try to break the public key first. The task title contains a big hint: WTC refers to the Twin Towers, which is a hint at twin primes. Let’s extract the modulus and exponent from the public key first. This already looks very fishy. Those \xff bytes show that the modulus is very close to a power of 2, multiplied by some number. Factoring this number would be impossible if we started from the beginning, but we can find the square root of the number and start from there. The following script does just that: This gives us p and q, which are indeed t

## Concept

Let’s extract the provided cry200.zip file: The extracted cry200 file is another ZIP file: So let’s extract it as well: This is an RSA task, so let’s try to break the public key first. The task title contains a big hint: WTC refers to the Twin Towers, which is a hint at twin primes. Let’s extract the modulus and exponent from the public key first. This already looks very fishy. Those \xff bytes show that the modulus is very close to a power of 2, multiplied by some number. Factoring this number would be impossible if we started from the beginning, but we can find the square root of the number and start from there. The following script does just that: This gives us p and q, which are indeed t

## Objective

Reproduce the documented solution for tinyCTF 2014: WTC RSA BBQ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file, openssl

## Phases

### analysis: Write-up

Let’s extract the provided cry200.zip file: The extracted cry200 file is another ZIP file: So let’s extract it as well: This is an RSA task, so let’s try to break the public key first. The task title contains a big hint: WTC refers to the Twin Towers, which is a hint at twin primes. Let’s extract the modulus and exponent from the public key first. This already looks very fishy. Those \xff bytes show that the modulus is very close to a power of 2, multiplied by some number. Factoring this number

```bash
unzip cry200.zip
Archive:  cry200.zip
  inflating: cry200
```

**Expected:** show that the modulus is very close to a power of 2, multiplied by some number.

### analysis: Write-up (command 2)

Let’s extract the provided cry200.zip file: The extracted cry200 file is another ZIP file: So let’s extract it as well: This is an RSA task, so let’s try to break the public key first. The task title contains a big hint: WTC refers to the Twin Towers, which is a hint at twin primes. Let’s extract the modulus and exponent from the public key first. This already looks very fishy. Those \xff bytes show that the modulus is very close to a power of 2, multiplied by some number. Factoring this number

```bash
file cry200
cry200: Zip archive data, at least v2.0 to extract
```

**Expected:** show that the modulus is very close to a power of 2, multiplied by some number.

### analysis: Write-up (command 3)

Let’s extract the provided cry200.zip file: The extracted cry200 file is another ZIP file: So let’s extract it as well: This is an RSA task, so let’s try to break the public key first. The task title contains a big hint: WTC refers to the Twin Towers, which is a hint at twin primes. Let’s extract the modulus and exponent from the public key first. This already looks very fishy. Those \xff bytes show that the modulus is very close to a power of 2, multiplied by some number. Factoring this number

```bash
unzip cry200
Archive:  cry200
  inflating: cipher.bin
  inflating: key.pem
```

**Expected:** show that the modulus is very close to a power of 2, multiplied by some number.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `tinyctf-2014/wtc-rsa-bbq/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/wtc-rsa-bbq/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
