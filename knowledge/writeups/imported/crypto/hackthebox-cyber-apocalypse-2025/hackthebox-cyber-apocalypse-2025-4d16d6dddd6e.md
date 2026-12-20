# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-12E0CE14C16CC295`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: coding/coding_enchanted_cipher/htb/solver.py
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_enchanted_cipher/htb/solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

#encode each word #apply affine cipher to each character #join ciphertext input plaintext and keys print answer

## Concept

#encode each word #apply affine cipher to each character #join ciphertext input plaintext and keys print answer

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- crypto

## Phases

### analysis: Review the documented script

#encode each word #apply affine cipher to each character #join ciphertext input plaintext and keys print answer

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
def affine(sentence, key_a, key_b):
    ciphertext = []
    #encode each word
    for word in sentence.split(" "):
        encoded = ""
        for i in range(len(word)):
            #apply affine cipher to each character
            apbt = "abcdefghijklmnopqrstuvwxyz"
            encoded = encoded + chr((apbt.index(word[i]) * key_a + key_b) % 26 + ord('a'))
        ciphertext.append(encoded)
    #join ciphertext
    return (" ").join(ciphertext)
#input plaintext and keys
plaintext, key_a, key_b = input().split(";")
#print answer
print(affine(plaintext, int(key_a), int(key_b)))
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `coding/coding_enchanted_cipher/htb/solver.py`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_enchanted_cipher/htb/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
