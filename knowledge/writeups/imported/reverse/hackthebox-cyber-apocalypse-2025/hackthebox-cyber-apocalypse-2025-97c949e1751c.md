# coding enchanted cipher

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-53BCB262CEADC8B9`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: coding/coding_enchanted_cipher/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_enchanted_cipher/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Enchanted Cipher 18th March 2025 Prepared By: xclow3n Challenge Author(s): makelaris Difficulty: Easy Classification: Official

## Concept

Enchanted Cipher 18th March 2025 Prepared By: xclow3n Challenge Author(s): makelaris Difficulty: Easy Classification: Official

## Objective

In this challenge, you are given an encoded message produced by an enchanted shifting cipher. The original plaintext consists of 3–7 randomly generated words, and the encryption process involves the following steps: Grouping Characters: The plaintext is stripped of spaces and punctuation, and its alphabetical characters are grouped into segments of 5. Shifting Letters: For each group, every letter is shifted by a random value between 1 and 25 (similar to a Caesar cipher). When a group ends, a new random shift is applied to the next group of 5 characters. After the encoded message, two additional lines are provided: 1. The total number of shift groups applied. 2. A list of the random shift va

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Input Format Explanation
- Example Walkthrough
- Code Walkthrough

## Tools

python

## Phases

### analysis: Input Format Explanation

The input consists of three parts provided on separate lines: 1. Encoded Message: A string that represents the encoded text. This text includes spaces and punctuation, which should be preserved during decryption. 2. Number of Shift Groups: An integer indicating how many groups of shifts were applied to the message. 3. Shift Values: A list (in string format) containing the random shift values used for each group. For example: [4, 7] Example Input: Encoded Message: "ibeqtsl" Number of Shift Groups

**Expected:** ibeqtsl
2
[4, 7]

### exploitation: Example Walkthrough

Given the example input above: Encoded Message: "ibeqtsl" Shift Groups: 2 Shifts: [4, 7] Decryption Process: 1. Grouping: The alphabetical characters are processed in order. They are grouped in blocks of 5 (ignoring any non-alphabetical characters). In this example, since there are 7 characters, the first 5 are decrypted with a shift of 4 and the remaining 2 with a shift of 7. 2. Decryption: Each letter in a group is shifted backward by its group's shift value (using modulo arithmetic for wrap-a

**Expected:** example

### exploitation: Code Walkthrough

Below is the complete solution code:

```python
import ast

encoded_text = input().rstrip("\n")
num_groups = int(input().strip())
shifts = ast.literal_eval(input().strip())

def decrypt_char(ch, shift):
    if ch.islower():
        return chr((ord(ch) - ord('a') - shift) % 26 + ord('a'))
    elif ch.isupper():
        return chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
    else:
        return ch

result = ""
alpha_count = 0

for ch in encoded_text:
    if ch.isalpha():
        group_index = alpha_count // 5
        shift_value = shifts[group_index]
        result += decrypt_char(ch, shift_value)
        alpha_count += 1
    else:
        result += ch

print(result)
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `coding/coding_enchanted_cipher/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_enchanted_cipher/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
