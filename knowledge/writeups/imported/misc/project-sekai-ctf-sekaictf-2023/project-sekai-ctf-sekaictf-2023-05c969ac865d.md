# a letter from the human resource management

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B9FF9B7C335F51D`
> Repository: project-sekai-ctf/sekaictf-2023
> Original path: misc/a-letter-from-the-human-resource-management/solution/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/misc/a-letter-from-the-human-resource-management/solution/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Sekaictf 2023
**Difficulty:** 

## Description

Now, there are several ways to approach the challenge. A difficult (but may be easy for some?) way for myself is to actually understand the assembly and do a hard reverse. I went for another path which I will explain below. With some searching, I found Human Resource Code to be an esolang explained on esolang wiki. The layout and instructions are very similar to the actual game, with a few differences (that we will manually correct later on). In "External Resources" section, it provices a Python Interpreter on TIO which we will be using. Here are a few things I modified to the Python interpreter, so it actually worked with the given instructions: Implement "ASKCHAR" instruction to replace "ASKSTRING" - because we ideally want to brute force the solution character by character. As we can see from the assembly, it checks on some conditions and then JUMP to either checkbox or crossbox. Ther

## Concept

We are given a txt file with the following contents: At first, one might think those labels "ciphertexts" are standard base64 encoded strings, however they cannot be decoded. Searching for the instructions with keyword "BUMPUP" "JUMPN", and re-checking the challenge title/description, we know this is a piece of source code for the Human Resource Machine assembly language. The goal seems to reverse the assembly from this game. If one has never played this game, I would recommend have a go at it or at least watch the gameplay tutorials. They may be very helpful. Essentially, all those operations/instructions are performed on the input and output is the result.

## Objective

Reproduce the documented solution for a letter from the human resource management and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Decoding the labels
- Decoding the labels (command 2)
- Decoding the labels (command 3)

## Tools

python, strings, file

## Phases

### analysis: Initial Analysis

We are given a txt file with the following contents: At first, one might think those labels "ciphertexts" are standard base64 encoded strings, however they cannot be decoded. Searching for the instructions with keyword "BUMPUP" "JUMPN", and re-checking the challenge title/description, we know this is a piece of source code for the Human Resource Machine assembly language. The goal seems to reverse the assembly from this game. If one has never played this game, I would recommend have a go at it o

Documented artifact:
COPYFROM 22
    COPYTO   20
    COPYTO   19

......

DEFINE COMMENT 0
eJwrZWBgSOY+pVsodLm5XWzuMSCXoYEnRSvB/rUeiK0vzNy30eKZ/S/HQCMQv1yzfNY1zYc9BTpfWrz1
LjcvNhRru2bG3NdjlTFRzVa6FKQm321R5TFP27JjYSYxID6jz2X3lnDV4FchRfk6IbkNILHS2PMyR5OF
okHsBakbm0C0UYVJjMJ+oej097w5EV9PZoLE9haXXdv/SfAyiP3pO2/Ozy8b9pV+m3EdxP9eKhQtU5Jx
FsS+VbJmcle12wSHehD+N6+pjmcFbxXPCv/Kk0tPV/2bB1IT2xA6s7rRbYJl07PqFx0zZue035n7vrV1
sUyj926QvHTfs+pTU8Ta3k9aM5l1euti1uk8K0Qmsu/81q+5CyQvNbsoP3TutsKORc+qk5fkNhxacrk5
e+GayYeW3Jl7f+nyJe/ms+8EqfNdmzHxz+ZzU0Ds5I03iq5v3d99favbhEMbi1Yf2nh9HUjc9sCiynv7
Bacf3PdzPYivfjKqI/G0Vt29M1p1O899afl8oaZz00XV/qCLaya7nFq0teDS0+0gdWqPGyvE7+itFL8z
ec3rB4u2Oj95uv3X88lrxF8uXxL54s5cxqddkxhGwSggAQAAS0PLkQ;

DEFINE LABEL 0
eJxTYmBg2OIXo+bgdU0xzSZTv9i8zaXZ0CiFSz+zm0v/x1QmI9HVn8w37Euz2Xv8ovPJC3u8z11mAIGk
EIXIglsNm+pOXlhff+0mSGhT3S2Vr6n9y3hjY+6B+E0Tzkr/mxijVjX5kdaDOYoRm9fq7dVff/AUSM5k
7UGh8AU7M35MFl3d0m9/koFIcKnFKZW3XSHFvTMlbX7Posp/PZeb5/dYtB/u2t89oXV/963GLy2xDVp1
8+vjyx/WmcTENjAHhTVbeL9v/

**Expected:** output is the result.

### exploitation: Decoding the labels

There are plenty of tools that can decode labels or comments from the game and displays them as image, one of them being hrm-tools. Decoding the comment gives Which tells us flag string is converted to ASCII numbers from 33 to 126, and they are stored in inbox. We are now able to continue decoding the labels. As per hint, those images were essentially some different numeral systems which you can found on List of numeral systems. Labels 0,1,2: Without reading the Wikipedia you know this is Roman

Documented artifact:
CXX -> 120
CXXI -> 121
LVI -> 56

**Expected:** reveal this is Eastern Arabic numerals.

### exploitation: Decoding the labels (command 2)

There are plenty of tools that can decode labels or comments from the game and displays them as image, one of them being hrm-tools. Decoding the comment gives Which tells us flag string is converted to ASCII numbers from 33 to 126, and they are stored in inbox. We are now able to continue decoding the labels. As per hint, those images were essentially some different numeral systems which you can found on List of numeral systems. Labels 0,1,2: Without reading the Wikipedia you know this is Roman

Documented artifact:
٣٢ -> 32
١٠٧ -> 107
٨٩ -> 89

**Expected:** reveal this is Eastern Arabic numerals.

### exploitation: Decoding the labels (command 3)

There are plenty of tools that can decode labels or comments from the game and displays them as image, one of them being hrm-tools. Decoding the comment gives Which tells us flag string is converted to ASCII numbers from 33 to 126, and they are stored in inbox. We are now able to continue decoding the labels. As per hint, those images were essentially some different numeral systems which you can found on List of numeral systems. Labels 0,1,2: Without reading the Wikipedia you know this is Roman

Documented artifact:
⠼⠛⠛ -> 77
⠼⠁⠚⠉ -> 103
⠼⠛⠓ -> 78

**Expected:** reveal this is Eastern Arabic numerals.

### exploitation: Solve the challenge

Now, there are several ways to approach the challenge. A difficult (but may be easy for some?) way for myself is to actually understand the assembly and do a hard reverse. I went for another path which I will explain below. With some searching, I found Human Resource Code to be an esolang explained on esolang wiki. The layout and instructions are very similar to the actual game, with a few differences (that we will manually correct later on). In "External Resources" section, it provices a Python

Documented artifact:
a:
ASK
INBOX
JUMPN b
JUMP c
b:
COPYTO 0
SUB 0
SUB 0
c:
OUTBOX
JUMP a

### exploitation: Solve the challenge (command 2)

Now, there are several ways to approach the challenge. A difficult (but may be easy for some?) way for myself is to actually understand the assembly and do a hard reverse. I went for another path which I will explain below. With some searching, I found Human Resource Code to be an esolang explained on esolang wiki. The layout and instructions are very similar to the actual game, with a few differences (that we will manually correct later on). In "External Resources" section, it provices a Python

```bash
python3 solve.py
8
INBOX::: 8
OUTBOX::: 8
-10
INBOX::: -10
OUTBOX::: 10
```

### exploitation: Solve the challenge (command 3)

Now, there are several ways to approach the challenge. A difficult (but may be easy for some?) way for myself is to actually understand the assembly and do a hard reverse. I went for another path which I will explain below. With some searching, I found Human Resource Code to be an esolang explained on esolang wiki. The layout and instructions are very similar to the actual game, with a few differences (that we will manually correct later on). In "External Resources" section, it provices a Python

Documented artifact:
COPYFROM NUM_120
COPYTO 0
COPYFROM NUM_121
COPYTO 1
COPYFROM NUM_56
COPYTO 2
COPYFROM NUM_32
COPYTO 3
...
COPYFROM NUM_5
COPYTO 18
COPYFROM NUM_14
COPYTO 21
COPYFROM NUM_0
COPYTO 22
COPYFROM NUM_666
COPYTO 23
COPYFROM NUM_444
COPYTO 24

## Source

- Repository: `project-sekai-ctf/sekaictf-2023`
- Path: `misc/a-letter-from-the-human-resource-management/solution/README.md`
- Commit: `4dc0f1fb2836c64b3a502e2538ba32530996b8c9`
- URL: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/misc/a-letter-from-the-human-resource-management/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
