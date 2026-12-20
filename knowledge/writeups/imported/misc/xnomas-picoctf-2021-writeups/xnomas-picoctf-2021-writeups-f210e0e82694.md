# What's your input

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCF96FF37929BC8F`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: What's_your_input/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/What's_your_input/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Looking at the in.py file that was provided we see this:

## Concept

Looking at the in.py file that was provided we see this:

## Objective

Reproduce the documented solution for What's your input and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- in.py
- Testing
- The solution

## Tools

netcat, python, file

## Phases

### analysis: in.py

Looking at the in.py file that was provided we see this:

```py
#!/usr/bin/python2 -u
import random

cities = open("./city_names.txt").readlines()
city = random.choice(cities).rstrip()
year = 2018

print("What's your favorite number?")
res = None
while not res:
    try:
        res = input("Number? ")
        print("You said: {}".format(res))
    except:
        res = None

if res != year:
    print("Okay...")
else:
    print("I agree!")

print("What's the best city to visit?")
res = None
while not res:
    try:
        res = input("City? ")
        print("You said: {}".format(res))
    except:
        res = None

if res == city:
    print("I agree!")
    flag = open("./flag").read()
    print(flag)
else:
    print("Thanks for your input!")
```

### analysis: Testing

I alawys open a python terminal to test my theory, so here it goes: Running this piece of code in a python 2.7 interpreter (online here ). I run it and enter the following:

```py
city = 'London'
res = input('City? ')
print("You said: {}".format(res))
```

**Expected:** City? city
You said: London

### exploitation: The solution

This is how my connection went:

```bash
nc mercury.picoctf.net 32114
What's your favorite number?
Number? 2018
You said: 2018
I agree!
What's the best city to visit?
City? city
You said: Burlington
I agree!
<REDACTED_FLAG>
```

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `What's_your_input/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/What's_your_input/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
