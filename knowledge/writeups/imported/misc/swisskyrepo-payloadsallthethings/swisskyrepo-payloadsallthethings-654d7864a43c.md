# Insecure Randomness

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28436A826E4C63A0`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: Insecure Randomness/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Insecure%20Randomness/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Methodology Time-Based Seeds GUID / UUID GUID Versions Mongo ObjectId Uniqid mt_rand Custom Algorithms References

## Concept

Methodology Time-Based Seeds GUID / UUID GUID Versions Mongo ObjectId Uniqid mt_rand Custom Algorithms References

## Objective

Reproduce the documented solution for Insecure Randomness and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Time-Based Seeds
- Time-Based Seeds (command 2)
- Tools
- mt_rand

## Tools

python

## Phases

### analysis: Time-Based Seeds

Many random number generators (RNGs) use the current system time (e.g., milliseconds since epoch) as a seed. This approach can be insecure because the seed value can be easily predicted, especially in automated or scripted environments. The RNG is seeded with the current time, making it predictable for anyone who knows or can estimate the seed value. By knowing the exact time, an attacker can regenerate the correct random value, here is an example for the date 2024-11-10 13:37.

```py
import random
import time

seed = int(time.time())
random.seed(seed)
print(random.randint(1, 100))
```

### analysis: Time-Based Seeds (command 2)

Many random number generators (RNGs) use the current system time (e.g., milliseconds since epoch) as a seed. This approach can be insecure because the seed value can be easily predicted, especially in automated or scripted environments. The RNG is seeded with the current time, making it predictable for anyone who knows or can estimate the seed value. By knowing the exact time, an attacker can regenerate the correct random value, here is an example for the date 2024-11-10 13:37.

```python
import random
import time

# Seed based on the provided timestamp
seed = int(time.mktime(time.strptime('2024-11-10 13:37', '%Y-%m-%d %H:%M')))
random.seed(seed)

# Generate the random number
print(random.randint(1, 100))
```

### analysis: Tools

Perform the documented Tools step.

```py
import math
import datetime

def uniqid(timestamp: float) -> str:
    sec = math.floor(timestamp)
    usec = round(1000000 * (timestamp - sec))
    return "%8x%05x" % (sec, usec)

def reverse_uniqid(value: str) -> float:
    sec = int(value[:8], 16)
    usec = int(value[8:], 16)
    return float(f"{sec}.{usec}")

tokens = ["6659cea087cd6" , "6659cea087cea"]
for token in tokens:
    t = float(reverse_uniqid(token))
    d = datetime.datetime.fromtimestamp(t)
    print(f"{token} - {t} => {d}")
```

### analysis: mt_rand

Breaking mt_rand() with two output values and no bruteforce. ambionics/mt_rand-reverse - Script to recover mt_rand()'s seed with only two outputs and without any bruteforce.

```bash
./display_mt_rand.php 12345678 123
712530069 674417379

./reverse_mt_rand.py 712530069 674417379 123 1
```

**Expected:** output values and no bruteforce.

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `Insecure Randomness/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Insecure%20Randomness/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
