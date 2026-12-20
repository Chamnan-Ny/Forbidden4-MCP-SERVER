---
id: challenge-what-s-your-input-262c8a
name: What's your input
description: Looking at the in.py file that was provided we see this:
category: misc
triggers: [what s your input, general, unknown, what, input]
tools: [netcat, python, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-f210e0e82694
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# What's your input

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-f210e0e82694.json` (`TECH-DCF96FF37929BC8F`)
**Source validation:** `imported`

## When to use

- What's your input
- general
- Unknown

## Steps

### 1. in.py

Looking at the in.py file that was provided we see this:

```python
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

### 2. Testing

I alawys open a python terminal to test my theory, so here it goes: Running this piece of code in a python 2.7 interpreter (online here ). I run it and enter the following:

```python
city = 'London'
res = input('City? ')
print("You said: {}".format(res))
```

**Expected:** City? city You said: London

### 3. The solution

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

## Placeholders to review

`REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
