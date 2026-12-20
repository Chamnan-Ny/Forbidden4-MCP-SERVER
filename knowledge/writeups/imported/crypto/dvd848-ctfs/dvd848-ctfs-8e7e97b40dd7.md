# Mr-Worldwide

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1DCBA169EC76CA3D`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/Mr-Worldwide.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/Mr-Worldwide.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

A musician left us a message. What's it mean?

## Concept

A musician left us a message. What's it mean?

## Objective

Reproduce the documented solution for Mr-Worldwide and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Description:
- Solution:
- Solution: (command 2)

## Tools

python

## Phases

### analysis: Description:

A musician left us a message. What's it mean?

Documented artifact:
<REDACTED_FLAG>

### exploitation: Solution:

These look like coordinates. If take the first letter of the location matching each of the coordinates, we get: Sometimes the location is a city, sometimes a region. Due to this reason, it's hard to solve the challenge programmatically. The closest I got is by using the geocode field of a geocoding service, via the following script: Output: Using other fields such as city or region provided worse results.

```python
import requests, re

flag = "<REDACTED_FLAG>"

def get_letter_from_coordinate(match):
    lat = match.group(1)
    long = match.group(2)
    r = requests.get("https://geocode.xyz/{},{}?json=1".format(lat, long))
    j = r.json()
    return j["geocode"][0]

print re.sub(r'\(([\d\.-]+), ([\d\.-]+)\)', get_letter_from_coordinate, flag)
```

**Expected:** [K]yoto             (35.028309, 135.753082)
[O]dessa            (46.469391, 30.740883)
[D]ayton            (39.758949, -84.191605)
[I]stanbul          (41.015137, 28.979530)
[A]bu Dhabi         (24.466667, 54.366669)
[K]uala Lumpur      (3.140853, 101.693207)
_
[A]ddis Ababa       (9.005401, 38.763611)
[L]oja              (-3.989038, -79.203560)
[A]msterdam         (52.377956, 4.897070)
[S]leepy Hollow     (41.085651, -73.858467)
[K]odiak            (57.790001, -152.407227)
[A]lexandria        (31.205753, 29.924526)
---------------------------------------------
<REDACTED_FLAG>

### exploitation: Solution: (command 2)

These look like coordinates. If take the first letter of the location matching each of the coordinates, we get: Sometimes the location is a city, sometimes a region. Due to this reason, it's hard to solve the challenge programmatically. The closest I got is by using the geocode field of a geocoding service, via the following script: Output: Using other fields such as city or region provided worse results.

```bash
root@kali:/media/sf_CTFs/pico/Mr-Worldwide# python solve.py
<REDACTED_FLAG>
```

**Expected:** [K]yoto             (35.028309, 135.753082)
[O]dessa            (46.469391, 30.740883)
[D]ayton            (39.758949, -84.191605)
[I]stanbul          (41.015137, 28.979530)
[A]bu Dhabi         (24.466667, 54.366669)
[K]uala Lumpur      (3.140853, 101.693207)
_
[A]ddis Ababa       (9.005401, 38.763611)
[L]oja              (-3.989038, -79.203560)
[A]msterdam         (52.377956, 4.897070)
[S]leepy Hollow     (41.085651, -73.858467)
[K]odiak            (57.790001, -152.407227)
[A]lexandria        (31.205753, 29.924526)
---------------------------------------------
<REDACTED_FLAG>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/Mr-Worldwide.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/Mr-Worldwide.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
