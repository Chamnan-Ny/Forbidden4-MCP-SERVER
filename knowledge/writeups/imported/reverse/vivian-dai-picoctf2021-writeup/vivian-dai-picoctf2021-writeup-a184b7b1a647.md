# keygenme-py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5768C6A340C01791`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Reverse Engineering/keygenme-py/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Reverse%20Engineering/keygenme-py/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

What stood out to me first was the following python code: After looking for the code that contained the word "key", you find It is likely that if check_key(user_key, bUsername_trial) returns true, it will lead to the flag so I looked at the function check_key. This code tells us that the key is the same length as "<REDACTED_FLAG>". This code shows that the first part of the flag is "<REDACTED_FLAG>" The remaining code in the function is 8 if statements in the format above where x is in the order 45362718. As the amount of if statements is equal to the remaining characters needed to find, I found the values that key[i] needs to be equal to using the code. The output i

## Concept

What stood out to me first was the following python code: After looking for the code that contained the word "key", you find It is likely that if check_key(user_key, bUsername_trial) returns true, it will lead to the flag so I looked at the function check_key. This code tells us that the key is the same length as "<REDACTED_FLAG>". This code shows that the first part of the flag is "<REDACTED_FLAG>" The remaining code in the function is 8 if statements in the format above where x is in the order 45362718. As the amount of if statements is equal to the remaining characters needed to find, I found the values that key[i] needs to be equal to using the code. The output i

## Objective

Reproduce the documented solution for keygenme-py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach
- Approach (command 2)
- Approach (command 3)

## Tools

python

## Phases

### analysis: Approach

What stood out to me first was the following python code: After looking for the code that contained the word "key", you find It is likely that if check_key(user_key, bUsername_trial) returns true, it will lead to the flag so I looked at the function check_key. This code tells us that the key is the same length as "<REDACTED_FLAG>". This code shows that the first part of the flag is "<REDACTED_FLAG>" The remaining code in the function is 8 if statements in the format abov

```python
key_part_static1_trial = "<REDACTED_FLAG>"
key_full_template_trial = key_part_static1_trial + key_part_dynamic1_trial + key_part_static2_trial
```

**Expected:** returns true, it will lead to the flag so I looked at the function check_key.

### analysis: Approach (command 2)

What stood out to me first was the following python code: After looking for the code that contained the word "key", you find It is likely that if check_key(user_key, bUsername_trial) returns true, it will lead to the flag so I looked at the function check_key. This code tells us that the key is the same length as "<REDACTED_FLAG>". This code shows that the first part of the flag is "<REDACTED_FLAG>" The remaining code in the function is 8 if statements in the format abov

```python
def enter_license():
    user_key = input("\nEnter your license key: ")
    user_key = user_key.strip()

    global bUsername_trial
    
    if check_key(user_key, bUsername_trial):
        decrypt_full_version(user_key)
    else:
        print("\nKey is NOT VALID. Check your data entry.\n\n")
```

**Expected:** returns true, it will lead to the flag so I looked at the function check_key.

### analysis: Approach (command 3)

What stood out to me first was the following python code: After looking for the code that contained the word "key", you find It is likely that if check_key(user_key, bUsername_trial) returns true, it will lead to the flag so I looked at the function check_key. This code tells us that the key is the same length as "<REDACTED_FLAG>". This code shows that the first part of the flag is "<REDACTED_FLAG>" The remaining code in the function is 8 if statements in the format abov

```python
if len(key) != len(key_full_template_trial):
    return False
```

**Expected:** returns true, it will lead to the flag so I looked at the function check_key.

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Reverse Engineering/keygenme-py/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Reverse%20Engineering/keygenme-py/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
