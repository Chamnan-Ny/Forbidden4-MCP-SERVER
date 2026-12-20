# LIT CTF 2026 - Extremely Original Write-Up - Cryptography

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E719667F34359B1C`
> Repository: CyberCoder-bit/LIT-CTF-2026
> Original path: crypto/extremely-original/extremely-original.md
> Source: https://github.com/CyberCoder-bit/LIT-CTF-2026/blob/5e7468044d869f5a0b698540435fdb1b22dfc4a6/crypto/extremely-original/extremely-original.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** LIT CTF 2026
**Difficulty:** 

## Description

I have combined all the steps into solve.py. In conclusion, here is a summary of the steps: 1. Convert everything to indices based on the base64 alphabet. 2. XOR it with the known plaintext to get the start of the key. 3. Use the start of the key to get LCG parameters. 4. Use LCG parameters to get the rest of the key. 5. Use the key to decode the ciphertext. 6. Convert from indices back to base64 alphabet. 7. Add curly braces and get <REDACTED_FLAG>.

## Concept

I have combined all the steps into solve.py. In conclusion, here is a summary of the steps: 1. Convert everything to indices based on the base64 alphabet. 2. XOR it with the known plaintext to get the start of the key. 3. Use the start of the key to get LCG parameters. 4. Use LCG parameters to get the rest of the key. 5. Use the key to decode the ciphertext. 6. Convert from indices back to base64 alphabet. 7. Add curly braces and get <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for LIT CTF 2026 - Extremely Original Write-Up - Cryptography and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python

## Phases

### exploitation: Solution

Step 1: Looking For Clues First, we can see that the challenge name is eXtremely ORiginal, which hides the word XOR in it, so the encryption is most likely XOR. I tried to use a repeating key by using the known LITCTF prefix, but it failed. Looking closer at the challenge description, we can notice it says "generated", so it probably used a common algorithm like Linear Congruential Generator (LCG). Next, we can notice that all the characters are from the base64 alphabet. So we can convert the kn

```bash
python3 convert.py
Converted Ciphertext: [40, 50, 14, 62, 20, 43, 12, 23, 28, 28, 50, 42, 30, 40, 54, 22, 62, 22, 0, 57, 35, 25, 15, 21, 23, 13, 18, 0, 50, 24, 21, 48, 6, 45]
Converted Known-Plaintext: [11, 8, 19, 2, 19, 5]
```

**Expected:** Output: Step 3: XOR After getting the ciphertext and the known plaintext, we use a common algorithm to reverse the XOR operation.

### exploitation: Solution (command 2)

Step 1: Looking For Clues First, we can see that the challenge name is eXtremely ORiginal, which hides the word XOR in it, so the encryption is most likely XOR. I tried to use a repeating key by using the known LITCTF prefix, but it failed. Looking closer at the challenge description, we can notice it says "generated", so it probably used a common algorithm like Linear Congruential Generator (LCG). Next, we can notice that all the characters are from the base64 alphabet. So we can convert the kn

Documented artifact:
plaintext ^ key = ciphertext
plaintext ^ key ^ plaintext = ciphertext ^ plaintext = key

**Expected:** Output: Step 3: XOR After getting the ciphertext and the known plaintext, we use a common algorithm to reverse the XOR operation.

### exploitation: Solution (command 3)

Step 1: Looking For Clues First, we can see that the challenge name is eXtremely ORiginal, which hides the word XOR in it, so the encryption is most likely XOR. I tried to use a repeating key by using the known LITCTF prefix, but it failed. Looking closer at the challenge description, we can notice it says "generated", so it probably used a common algorithm like Linear Congruential Generator (LCG). Next, we can notice that all the characters are from the base64 alphabet. So we can convert the kn

```bash
python3 xor.py
Known Key: [35, 58, 29, 60, 7, 46]
```

**Expected:** Output: Step 3: XOR After getting the ciphertext and the known plaintext, we use a common algorithm to reverse the XOR operation.

## Source

- Repository: `CyberCoder-bit/LIT-CTF-2026`
- Path: `crypto/extremely-original/extremely-original.md`
- Commit: `5e7468044d869f5a0b698540435fdb1b22dfc4a6`
- URL: https://github.com/CyberCoder-bit/LIT-CTF-2026/blob/5e7468044d869f5a0b698540435fdb1b22dfc4a6/crypto/extremely-original/extremely-original.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
