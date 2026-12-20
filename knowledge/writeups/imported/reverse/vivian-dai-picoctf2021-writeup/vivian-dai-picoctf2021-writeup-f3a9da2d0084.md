# Transformation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4513B082A78411BC`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Reverse Engineering/Transformation/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Reverse%20Engineering/Transformation/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I wonder what this really is... enc ''.join([chr((ord(flag[i]) << 8) + ord(flag[i + 1])) for i in range(0, len(flag), 2)])

## Concept

I wonder what this really is... enc ''.join([chr((ord(flag[i]) << 8) + ord(flag[i + 1])) for i in range(0, len(flag), 2)])

## Objective

Reproduce the documented solution for Transformation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach
- Approach (command 2)

## Tools

python, file

## Phases

### analysis: Approach

Because the code given in the description used ord() and chr() which are used in Python when changing from decimal to ascii values, I tried placing the characters in the file into an online convertor and got the numbers: 28777,25455,17236,18043,12598,24418,26996,29535,26990,29556,13108,25695,28518,24376,24368,13411,12343,13872,25725 Upon further analyzing the code given in the description, we can deduce that the value is equal to the characters in the file and the flag is the value of the array

```python
''.join([chr((ord(flag[i]) << 8) + ord(flag[i + 1])) for i in range(0, len(flag), 2)])
```

**Expected:** 28777 = ord(flag[0]) << 8 + ord(flag[1])
ord('p') <<8 + ord('i')
= 112 << 8 + 105
= 28672 + 105 = 28777

### analysis: Approach (command 2)

Because the code given in the description used ord() and chr() which are used in Python when changing from decimal to ascii values, I tried placing the characters in the file into an online convertor and got the numbers: 28777,25455,17236,18043,12598,24418,26996,29535,26990,29556,13108,25695,28518,24376,24368,13411,12343,13872,25725 Upon further analyzing the code given in the description, we can deduce that the value is equal to the characters in the file and the flag is the value of the array

```java
public class Transformation {
    public static void main (String[] args){
        int sum[] = {28777, 25455, 17236, 18043, 12598, 24418, 26996, 29535, 26990, 29556, 13108, 25695, 28518, 24376, 24368, 13411, 12343, 13872, 25725};
        for(int j = 0; j = 0){
                    System.out.print(Character.toString((char) i) + Character.toString((char) (sum[j] - (i << 8))));
                }
            }
        }
    }
}
```

**Expected:** 28777 = ord(flag[0]) << 8 + ord(flag[1])
ord('p') <<8 + ord('i')
= 112 << 8 + 105
= 28672 + 105 = 28777

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Reverse Engineering/Transformation/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Reverse%20Engineering/Transformation/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
