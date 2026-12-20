# crackme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EBD9EC22C163DF49`
> Repository: Adamkadaban/CTFs
> Original path: 1.CTFs/PicoCTF 2021/rev/crackme-py/crackme.py
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/PicoCTF%202021/rev/crackme-py/crackme.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** picoCTF
**Difficulty:** 

## Description

Hiding this really important number in an obscure piece of code is brilliant! AND it's encrypted! We want our biggest client to know his information is safe with us. Reference alphabet # Encryption key # Storage for decoded secret # decode loop

## Concept

Hiding this really important number in an obscure piece of code is brilliant! AND it's encrypted! We want our biggest client to know his information is safe with us. Reference alphabet # Encryption key # Storage for decoded secret # decode loop

## Objective

Use the documented crackme script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- crackme
- reverse_engineering

## Phases

### analysis: Review the documented script

Hiding this really important number in an obscure piece of code is brilliant! AND it's encrypted! We want our biggest client to know his information is safe with us. Reference alphabet # Encryption key # Storage for decoded secret # decode loop

**Expected:** The script's inputs and assumptions match the target.

### exploitation: crackme

Run the documented crackme script with challenge-specific values.

```python
# Hiding this really important number in an obscure piece of code is brilliant!
# AND it's encrypted!
# We want our biggest client to know his information is safe with us.
bezos_cc_secret = "A:4@r%uL`M-^M0c0AbcM-MFE0cdhb52g2N"

# Reference alphabet
alphabet = "!\"#$%&'()*+,-./0123456789:;?@ABCDEFGHIJKLMNOPQRSTUVWXYZ"+ \
            "[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~"

def decode_secret(secret):
    """ROT47 decode

    NOTE: encode and decode are the same operation in the ROT cipher family.
    """

    # Encryption key
    rotate_const = 47

    # Storage for decoded secret
    decoded = ""

    # decode loop
    for c in secret:
        <REDACTED_SECRET> = alphabet.find(c)
        original_index = (index + rotate_const) % len(alphabet)
        decoded = decoded + alphabet[original_index]

    print(decoded)

def choose_greatest():
    """Echo the largest of the two numbers given by the user to the program

    Warning: this function was written quickly and needs proper error handling
    """

    user_value_1 = input("What's your first number? ")
    user_value_2 = input("What's your second number? ")
    greatest_value = user_value_1 # need a value to return if 1 & 2 are equal

    if user_value_1 > user_value_2:
        greatest_value = user_value_1
    elif user_value_1 < user_value_2:
        greatest_value = user_value_2

    print( "The number with largest positive magnitude is "
        + str(greatest_value) )

decode_secret(bezos_cc_secret)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `1.CTFs/PicoCTF 2021/rev/crackme-py/crackme.py`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/PicoCTF%202021/rev/crackme-py/crackme.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
