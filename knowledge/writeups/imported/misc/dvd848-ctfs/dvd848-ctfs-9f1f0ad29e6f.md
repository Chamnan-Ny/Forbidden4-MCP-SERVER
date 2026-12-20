# Moscow - Apartment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81E6ABEEEE046BE1`
> Repository: Dvd848/CTFs
> Original path: 2021_GoogleCTF_BQ/2_Moscow_-_Apartment.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_GoogleCTF_BQ/2_Moscow_-_Apartment.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021 GoogleCTF BQ
**Difficulty:** 

## Description

It’s a cold day, and the snow is falling horizontally. It pierces your sight. You better use those extra pairs of socks that you were strangely given by the driver. Someone is waving on the other side of the street. You walk over to her. "Hi AGENT, I’m AGENT X, we’ve found the apartment of a person that we suspect got something to do with the mission. Come along!." Challenge: Logic Lock (misc) It turned out suspect's appartment has an electronic lock. After analyzing the PCB and looking up the chips you come to the conclusion that it's just a set of logic gates!

## Concept

It’s a cold day, and the snow is falling horizontally. It pierces your sight. You better use those extra pairs of socks that you were strangely given by the driver. Someone is waving on the other side of the street. You walk over to her. "Hi AGENT, I’m AGENT X, we’ve found the apartment of a person that we suspect got something to do with the mission. Come along!." Challenge: Logic Lock (misc) It turned out suspect's appartment has an electronic lock. After analyzing the PCB and looking up the chips you come to the conclusion that it's just a set of logic gates!

## Objective

Reproduce the documented solution for Moscow - Apartment and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

We need to find the input that will produce the expected output of 1. We'll just implement the circuit in Python and try all possibilities: Output:

```python
import itertools

def AND (a, b):
    return a and b

def OR(a, b):
    return a or b

def XOR (a, b):
    return a ^ b

def NOT(a):
    return not a

def NOR(a, b):
    return not (a or b)

def circuit(inputs):
    return AND(
            AND(
                NOR(
                    inputs['A'],
                    NOT(inputs['B'])
                ),
                NOR(
                    OR(
                        NOT(inputs['C']),
                        inputs['D']
                    ),
                    OR(
                        inputs['E'],
                        NOT(inputs['F'])
                    )
                )
            ),
            
            AND(
                AND(
                    NOR(
                        inputs['G'],
                        inputs['H']
                    ),
                    XOR(
                        inputs['H'],
                        inputs['I']
                    )
                ),
                AND(
                    inputs['I'],
                    inputs['J']
                )
            )
        )

letters = "ABCDEFGHIJ"

for combination in itertools.product([0, 1], repeat = len(letters)):
    inputs = {letter: value for letter, value in zip(letters, combination)}
    if circuit(inputs) == 1:
        print (inputs)
        print("<REDACTED_FLAG>".format("".join(sorted(c for c, v in inputs.items() if v == 1))))
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/2_Moscow_-_Apartment]
└─$ python3 solve.py
{'A': 0, 'B': 1, 'C': 1, 'D': 0, 'E': 0, 'F': 1, 'G': 0, 'H': 0, 'I': 1, 'J': 1}
<REDACTED_FLAG>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_GoogleCTF_BQ/2_Moscow_-_Apartment.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_GoogleCTF_BQ/2_Moscow_-_Apartment.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
