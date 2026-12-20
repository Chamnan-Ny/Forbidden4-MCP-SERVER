# 2025 IAI Tech Riddle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-58724FF96DA75E9F`
> Repository: Dvd848/CTFs
> Original path: 2025_IAI_TechRiddle/README.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_IAI_TechRiddle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** 2025 IAI TechRiddle
**Difficulty:** 

## Description

The set of challenges composing the riddle is hidden within a short interview with Riki A., Director of Innovation and Corporate Development at the IAI. The interviewer, Alon G., asks Riki a set of questions. Her responses contain hints needed in order to decipher the strange icons in the background. One key observation (which took quite a while to arrive to) is that each question the interviewer asks is read from a different card, and each card has a different color which matches the color of some items in the background. This was especially hard to understand since the colors on the YouTube were somehow distorted. In the image above we can see the a comparison of the same frame from both t

## Concept

The set of challenges composing the riddle is hidden within a short interview with Riki A., Director of Innovation and Corporate Development at the IAI. The interviewer, Alon G., asks Riki a set of questions. Her responses contain hints needed in order to decipher the strange icons in the background. One key observation (which took quite a while to arrive to) is that each question the interviewer asks is read from a different card, and each card has a different color which matches the color of some items in the background. This was especially hard to understand since the colors on the YouTube were somehow distorted. In the image above we can see the a comparison of the same frame from both t

## Objective

Reproduce the documented solution for 2025 IAI Tech Riddle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge #1: Light Blue
- Challenge #1: Light Blue (command 2)
- Challenge #1: Light Blue (command 3)
- Challenge #3: Orange

## Tools

python, file

## Phases

### analysis: Challenge #1: Light Blue

In this question, Riki is asked how much fuel a jet can carry, and responds that thanks to different developments an F-15 can carry up to 36,000 pounds. In the background, we have fuel icons, and each icon is assigned a number and a set of characters. Let's try to see of there's any combination that can give us exactly 36,000, using the following (AI-generated) code: Output: Great, we found one match! But what does this spell out? Let's try finding all the different words we can construct from t

```python
arr = [
    ("M", 10670),
    ("ER", 4100),
    ("O", 7560),
    ("AL", 11320),
    ("ST", 11410),
    ("BU", 10890),
    ("RE", 5240),
    ("CO", 3030)
]

def find_subsets_by_value(items, target):
    values = [v for (_, v) in items]
    labels = [l for (l, _) in items]
    results = []

    def backtrack(i, cur_sum, path):
        if cur_sum == target:
            results.append(path.copy())
            return
        if cur_sum > target or i >= len(values):
            return
        # include current
        path.append(i)
        backtrack(i + 1, cur_sum + values[i], path)
        path.pop()
        # exclude current
        backtrack(i + 1, cur_sum, path)

    backtrack(0, 0, [])
    # convert index lists back to (label, value) tuples
    return [[(labels[idx], values[idx]) for idx in idx_list] for idx_list in results]

target = 36000

subsets = find_subsets_by_value(arr, target)
if subsets:
    print(f"Found {len(subsets)} subset(s) summing to {target}:")
    for subset in subsets:
        print(subset)
else:
    print(f"No subset sums to {target}.")
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/iai]
└─$ python3 light_blue.py
Found 1 subset(s) summing to 36000:
[('M', 10670), ('ST', 11410), ('BU', 10890), ('CO', 3030)]

### analysis: Challenge #1: Light Blue (command 2)

In this question, Riki is asked how much fuel a jet can carry, and responds that thanks to different developments an F-15 can carry up to 36,000 pounds. In the background, we have fuel icons, and each icon is assigned a number and a set of characters. Let's try to see of there's any combination that can give us exactly 36,000, using the following (AI-generated) code: Output: Great, we found one match! But what does this spell out? Let's try finding all the different words we can construct from t

```python
for subset in subsets:
    for ordering in [list(perm) for perm in permutations(subset)]:
        word = "".join(label for label, _ in ordering)
        print(word)
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/iai]
└─$ python3 light_blue.py
Found 1 subset(s) summing to 36000:
[('M', 10670), ('ST', 11410), ('BU', 10890), ('CO', 3030)]

### analysis: Challenge #1: Light Blue (command 3)

In this question, Riki is asked how much fuel a jet can carry, and responds that thanks to different developments an F-15 can carry up to 36,000 pounds. In the background, we have fuel icons, and each icon is assigned a number and a set of characters. Let's try to see of there's any combination that can give us exactly 36,000, using the following (AI-generated) code: Output: Great, we found one match! But what does this spell out? Let's try finding all the different words we can construct from t

Documented artifact:
MSTBUCO
MSTCOBU
MBUSTCO
MBUCOST
MCOSTBU
MCOBUST
STMBUCO
STMCOBU
STBUMCO
STBUCOM
STCOMBU
STCOBUM
BUMSTCO
BUMCOST
BUSTMCO
BUSTCOM
BUCOMST
BUCOSTM
COMSTBU
COMBUST
COSTMBU
COSTBUM
COBUMST
COBUSTM

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/iai]
└─$ python3 light_blue.py
Found 1 subset(s) summing to 36000:
[('M', 10670), ('ST', 11410), ('BU', 10890), ('CO', 3030)]

### analysis: Challenge #3: Orange

We get two images: If we compare the two images, we can see that some of the boxes are moving. This looks very much related to the "map" in the background. We can stack all the images on top each other to get a sense of where each box is going: The boxes from the first image remain orange, while the boxes from the second image were transformed to purple in order to easily distinguish between the "before" and "after" states. In this part of the interview, Riki explains how realtime navigation cha

```bash
┌──(user@kali3)-[/media/sf_CTFs/iai]
└─$ python3 -c '
from itertools import permutations
for ordering in permutations(["LL","FO","OW","ER"]):
    print("".join(ordering))
' | while read w; do aspell -a --mode=none <<<"$w" | grep -q '^*' && echo "$w"; done
FOLLOWER
```

### analysis: Challenge #4: Gray

This is the final challenge. In this challenge, we get a text file called "final_url_format.txt" with the contents of tinyurl.com/iai2025-answer, and a WAV file called hidden_words.wav. The contents of the Wav file is indistinguishable, but the spectrogram is quite interesting: Combined with the gray sequence of numbers, even an LLM was able to figure out what to do: Output: The link https://tinyurl.com/IAI2025-POSSIBILITIES took us back to the initial landing page, concluding the challenge.

```python
key = "KNOWLEDGESHIP"
moves = [5, 1, 4, -4, -3, -3, 5, 5, 4, 1, 1, -4, 3]

for i, m in enumerate(moves):
    print(chr(ord(key[i]) + m), end='')
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/iai]
└─$ sox hidden_words.wav  -n spectrogram
...
┌──(user@kali3)-[/media/sf_CTFs/iai]
└─$ python3 gray.py
POSSIBILITIES

## Source

- Repository: `Dvd848/CTFs`
- Path: `2025_IAI_TechRiddle/README.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_IAI_TechRiddle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
