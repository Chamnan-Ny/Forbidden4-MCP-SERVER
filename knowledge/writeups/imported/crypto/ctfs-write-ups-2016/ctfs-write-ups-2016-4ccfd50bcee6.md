# Cyber Security Challenge 2016: This looks random

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57BA1DA6A39D9666`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/Cryptography/This-looks-random/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Cryptography/This-looks-random/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: Cryptography Points: 40 Challenge designer: Daan Raman Description: There is no way you are solving this challenge - it’s generating random strings of text! Note: don’t reverse the executable unless you like pain. The solution is a 9 letter Italian word, all lower case. The executable is non-harmful and can be run on a UNIX system (compiled on Kali). Hints: Perform a statistical analysis of each line printed, and see if you find a pattern.

## Concept

Category: Cryptography Points: 40 Challenge designer: Daan Raman Description: There is no way you are solving this challenge - it’s generating random strings of text! Note: don’t reverse the executable unless you like pain. The solution is a 9 letter Italian word, all lower case. The executable is non-harmful and can be run on a UNIX system (compiled on Kali). Hints: Perform a statistical analysis of each line printed, and see if you find a pattern.

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: This looks random and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, strings

## Phases

### analysis: Write-up

If you run the program, it will print out apparently random strings, however, there is a statistical bias in the strings, on the letter A. Their frequency of appearance is linked to the fibonacci sequence. The challenge is in some way “solving itself” - it creates random strings until it has found one that matches the number of “A” characters identical to the Fibonacci number at that position in the sequence - so statistically less A’s in the first sentences printed, and more A’s in the later se

```python
import random, string
import collections

def randomword(length):
   return ''.join(random.choice(string.lowercase) for i in range(length))

arr=[0, 51, 1, 62, 1, 89, 2, 66, 3, 100, 5, 289, 8, 192, 13, 223, 21, 22, 34, 10, 55, 4, 89]
c=0
search_char = "a"

while len(arr) > 0:
   c=c+1
   print str(c) + "\r",
   numbers_char_matched = 0
   stri =  randomword(160)
   str_count = stri.count(search_char)

   if str_count == arr[0]:
	print str(stri)
	arr.pop(0)
	arr.pop(0)
```

### analysis: Write-up (command 2)

If you run the program, it will print out apparently random strings, however, there is a statistical bias in the strings, on the letter A. Their frequency of appearance is linked to the fibonacci sequence. The challenge is in some way “solving itself” - it creates random strings until it has found one that matches the number of “A” characters identical to the Fibonacci number at that position in the sequence - so statistically less A’s in the first sentences printed, and more A’s in the later se

```python
>>> import collections
>>> letters = collections.Counter('string')
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/Cryptography/This-looks-random/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Cryptography/This-looks-random/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
