---
id: challenge-rpng-guessing-08982a
name: rpng guessing
description: Suppose that the following RPNG program in Python. The seed, which is used for the random number generator, is generated from the time when the program runs. If we can get the seed, we can generate the same number as this program.
category: pwn
triggers: [rpng guessing, general, unknown, rpng, guessing]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-b25d5fed2136
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# rpng guessing

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-b25d5fed2136.json` (`TECH-3A510CC0A7752DF4`)
**Source validation:** `imported`

## When to use

- rpng guessing
- general
- Unknown

## Steps

### 1. Investigation

Suppose that the following RPNG program in Python. The seed, which is used for the random number generator, is generated from the time when the program runs. If we can get the seed, we can generate the same number as this program.

```python
import random
import time

seed = int(time.time())

random.seed(seed)

num = random.randint(1, 100)
print("Generated number: ", num)
```

### 2. Get the Seed from Target System Time

If we can know when the program executed in target system, we may be able to calculate the seed from the system time of the target. We can calculate it in online tools like Epoch Converter. When retrieving the seed, we can put it on the original code as below. As a result, we can get the same number whenever we run the program.

```python
# This is the seed which is retrieved from the time generated random numbers.
seed = 1724169824
random.seed(seed)
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
