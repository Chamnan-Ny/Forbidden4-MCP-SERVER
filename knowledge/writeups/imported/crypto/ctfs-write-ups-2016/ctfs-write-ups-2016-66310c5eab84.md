# Hack the Vote CTF 2016 : topkek-50

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3913E116D6213A01`
> Repository: ctfs/write-ups-2016
> Original path: hack-the-vote-ctf-2016/crypto/topkek-50/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/hack-the-vote-ctf-2016/crypto/topkek-50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Hack The Vote CTF 2016
**Difficulty:** 

## Description

Attacking this challenge from a computer-esque direction assumes TOP is 1 and KEK is 0. Because they never repeat directly after another, it appears the varying quantity of exclamation points following each TOP or KEK indicate how many times that digit is used. We don't know which is 0 and which is 1 so we had to switch between until it came out correctly. Here is a Python script (courtesy John Hammond) that will decipher the text: Executing this script on the ciphertext file should provide you with the flag: <REDACTED_FLAG>

## Concept

Attacking this challenge from a computer-esque direction assumes TOP is 1 and KEK is 0. Because they never repeat directly after another, it appears the varying quantity of exclamation points following each TOP or KEK indicate how many times that digit is used. We don't know which is 0 and which is 1 so we had to switch between until it came out correctly. Here is a Python script (courtesy John Hammond) that will decipher the text: Executing this script on the ciphertext file should provide you with the flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Hack the Vote CTF 2016 : topkek-50 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, file, john

## Phases

### analysis: Write-up

Attacking this challenge from a computer-esque direction assumes TOP is 1 and KEK is 0. Because they never repeat directly after another, it appears the varying quantity of exclamation points following each TOP or KEK indicate how many times that digit is used. We don't know which is 0 and which is 1 so we had to switch between until it came out correctly. Here is a Python script (courtesy John Hammond) that will decipher the text: Executing this script on the ciphertext file should provide you

```python
import binascii

reader = open("kek.txt", "r")
contents = reader.read()
reader.close()

parts = contents.split()
output = []
for part in parts:
  if "KEK" in part:
    character = "0"
  else:
    character = "1"
  multiplier = part.count("!")
  output.append(character * multiplier)
  end = "".join(output)
  print("".join([chr(int(end[i:i + 8], 2)) for i in range(len(end), 8)]))
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `hack-the-vote-ctf-2016/crypto/topkek-50/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/hack-the-vote-ctf-2016/crypto/topkek-50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
