# solve HS384

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C24947F990FBA7E1`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/GWDx/17/solve-HS384.py
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/GWDx/17/solve-HS384.py
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

longest common substring # check whether left == right or not split N into M parts, each part is at least 1 return all possible ways for example, split(4, 2) returns [[1, 3], [2, 2], [3, 1]] given a string and length, return all possible ways to repeat consonant letters for example, repeat('abc', 4) returns ['abbc', 'abcc'] repeat('abc', 5) returns ['abccc', 'abbcc', 'abbbc']

## Concept

longest common substring # check whether left == right or not split N into M parts, each part is at least 1 return all possible ways for example, split(4, 2) returns [[1, 3], [2, 2], [3, 1]] given a string and length, return all possible ways to repeat consonant letters for example, repeat('abc', 4) returns ['abbc', 'abcc'] repeat('abc', 5) returns ['abccc', 'abbcc', 'abbbc']

## Objective

Use the documented solve HS384 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve HS384
- miscellaneous

## Phases

### analysis: Review the documented script

longest common substring # check whether left == right or not split N into M parts, each part is at least 1 return all possible ways for example, split(4, 2) returns [[1, 3], [2, 2], [3, 1]] given a string and length, return all possible ways to repeat consonant letters for example, repeat('abc', 4) returns ['abbc', 'abcc'] repeat('abc', 5) returns ['abccc', 'abbcc', 'abbbc']

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve HS384

Run the documented solve HS384 script with challenge-specific values.

```python
from hashlib import sha384
# longest common substring
import pylcs

def check_equals(left, right):
    # check whether left == right or not
    if left != right:
        print(left)
        print(right)

secret = b'ustc.edu.cn'

allConsonant = 'bcdfghjklmnpqrstvwxyz'

# split N into M parts, each part is at least 1
# return all possible ways
# for example, split(4, 2) returns [[1, 3], [2, 2], [3, 1]]
def split(N, M):
    if M == 1:
        return [[N]]
    else:
        return [[i] + j for i in range(1, N) for j in split(N - i, M - 1)]

# given a string and length, return all possible ways to repeat consonant letters
# for example, repeat('abc', 4) returns ['abbc', 'abcc']
# repeat('abc', 5) returns ['abccc', 'abbcc', 'abbbc']
def repeat(string, length):
    consonantChar = [i for i in string if i in allConsonant]
    vowelChar = [i for i in string if i not in consonantChar]
    consonantCount = len(consonantChar)
    vowelCount = len(vowelChar)
    consonantTarget = length - vowelCount

    allPossible = split(consonantTarget, consonantCount)
    # print(allPossible)
    result = []
    for allRepeatTime in allPossible:
        temp = ''
        consonantCharIndex = 0
        for char in string:
            if char in consonantChar:
                temp += char * allRepeatTime[consonantCharIndex]
                consonantCharIndex += 1
            else:
                temp += char
        result.append(temp)

    # print(result)
    return result

# repeat('abec', 6)
allPossibleSecret = repeat('ustce.edu.cn', 39)

for possibleSecret in allPossibleSecret:
    possibleSecret = possibleSecret.encode()
    check_equals(len(possibleSecret), 39)
    # check secret hash
    secret_sha384 = 'ec18f9dbc4aba825c7d4f9c726db1cb0d0babf47fa170f33d53bc62074271866a4e4d1325dc27f644fdad'

    # check_equals(sha384(secret).hexdigest(), secret_sha384)

    fullSHA = sha384(possibleSecret).hexdigest()

    # if lcs > 32, print it
    if pylcs.lcs(fullSHA, secret_sha384) > 48:
        print(fullSHA)
        print(secret_sha384)
        print(possibleSecret)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/GWDx/17/solve-HS384.py`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/GWDx/17/solve-HS384.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
