# Ghost Writer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FA93D7C6A3163AF0`
> Repository: apoirrier/CTFs-writeups
> Original path: PBCTF2021/Misc/GhostWriter.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PBCTF2021/Misc/GhostWriter.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** PBCTF 2021
**Difficulty:** 

## Description

By listening at the file, we hear someone typing on a keyboard. We also see that each keystroke has slightly different sound, but we hope same keys have similar sounds.

## Concept

Reproduce the documented solution for Ghost Writer and recover the flag.

## Objective

Reproduce the documented solution for Ghost Writer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 7/7 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)
- Separating keystrokes

## Tools

python, file, dcode, git, docker

## Phases

### exploitation: Solution

I looked at Google and found this acoustic keylogger Git repository. I installed the Docker container provided, and then tinkered with it. My solution consists of several steps: first I separate the keystrokes then I extract features from each keystroke then I group keystrokes that are similar, giving me a string with at most 27 different characters (letters plus space) I solve the monoalphabetic substitution cipher as I know the text is in English. To use the library, I had to add some missing

```bash
docker exec -it acoustic-keylogger_env_1 apt update
docker exec -it acoustic-keylogger_env_1 apt install libsndfile1-dev
```

### exploitation: Solution (command 2)

I looked at Google and found this acoustic keylogger Git repository. I installed the Docker container provided, and then tinkered with it. My solution consists of several steps: first I separate the keystrokes then I extract features from each keystroke then I group keystrokes that are similar, giving me a string with at most 27 different characters (letters plus space) I solve the monoalphabetic substitution cipher as I know the text is in English. To use the library, I had to add some missing

```bash
docker exec -it acoustic-keylogger_env_1 jupyter notebook list
```

### exploitation: Solution (command 3)

I looked at Google and found this acoustic keylogger Git repository. I installed the Docker container provided, and then tinkered with it. My solution consists of several steps: first I separate the keystrokes then I extract features from each keystroke then I group keystrokes that are similar, giving me a string with at most 27 different characters (letters plus space) I solve the monoalphabetic substitution cipher as I know the text is in English. To use the library, I had to add some missing

```python
from acoustic_keylogger.audio_processing import *
from acoustic_keylogger.unsupervised import *
from sklearn.preprocessing import MinMaxScaler

data = wav_read("output.wav")
```

### analysis: Separating keystrokes

I want to use the detect_keystrokes function from the library to separate each keystroke. What it does is simple: it first defines a threshold based on silence in the file, then browses the sound file to detect when there is sound, and separate in between. Yet I had some issues, as the function requires to have 5 seconds of silence at the front of my file. But instead of adding it artificially, I just removed the line threshold = silence_threshold(sound_data, output=output) and put down a hardco

```python
keystrokes = detect_keystrokes(data, threshold=100)
```

**Expected:** output=output) and put down a hardcoded value.

### exfiltration: Extracting features

There is a function for that. I also chose to normalize the features.

```python
X = [extract_features(x) for x in keystrokes]
X_norm = MinMaxScaler().fit_transform(X)
```

### analysis: Grouping similar keystrokes

It seemed to me that the first feature was enough to differentiate keystrokes. To be certain, I computed the different number of values: And I got back 25. Thus I could group similar keystrokes by assigning them a random corresponding letter: Note that I guessed from the sound file and because it is the most occurring letter that the attributed letter d corresponds in reality to a space. This is what I get: abc efg bfe hcijk lk f hmniba klac abc ojk pnkfqqg rccqce abmljib abc mfnk plm abc pnmoa

```python
len(set([x[0] for x in X_norm]))
```

### analysis: Grouping similar keystrokes (command 2)

It seemed to me that the first feature was enough to differentiate keystrokes. To be certain, I computed the different number of values: And I got back 25. Thus I could group similar keystrokes by assigning them a random corresponding letter: Note that I guessed from the sound file and because it is the most occurring letter that the attributed letter d corresponds in reality to a space. This is what I get: abc efg bfe hcijk lk f hmniba klac abc ojk pnkfqqg rccqce abmljib abc mfnk plm abc pnmoa

```python
letters = {}
phrase = []
current_letter = ord('a')
for x in X_norm:
    if x[0] not in letters:
        letters[x[0]] = current_letter
        current_letter += 1
    phrase.append(letters[x[0]])
print("".join([chr(x) for x in phrase]).replace("d", " "))
```

### analysis: Solving the monoalphabetic cipher

I used dcode to solve it automatically. This is the text I got: Flag:

**Expected:** THE DAY HAD BEGUN ON A BRIGHT NOTE THE SUN FINALLY PEELED THROUGH THE RAIN FOR THE FIRST TIME IN A WEEL AND THE FLAG IS PBCTF OPEN BRACE MECHANICAL LEYBOARDS ARE LOUD CLOSE BRACE AND THE BIRDS WERE SINGING IN ITS WARMTH THERE WAS NO WAY TO ANTICIPATE WHAT WAS ABOUT TO HAPPEN

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `PBCTF2021/Misc/GhostWriter.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PBCTF2021/Misc/GhostWriter.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
