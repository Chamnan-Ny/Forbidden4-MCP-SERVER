# Benford's Law Firm, LLC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-576C23476DF5C645`
> Repository: apoirrier/CTFs-writeups
> Original path: Dawg2020/Forensics/benford_law_firm.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/Dawg2020/Forensics/benford_law_firm.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Dawg 2020
**Difficulty:** 

## Description

Someone's faking their finances. Can you figure out which file has fake financial data? A zip is joined.

## Concept

Reproduce the documented solution for Benford's Law Firm, LLC and recover the flag.

## Objective

Reproduce the documented solution for Benford's Law Firm, LLC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

We unzip the file and this gives us hundreds of CSV files, with each a different flag as their name. They look like this I find that there is no mathematical relations between the numbers. So I try to see if the title might be a hint, and yes, Benford's Law is a statistics law (https://en.wikipedia.org/wiki/Benford%27s_law). It says that the first digit of a series of integers follows Benford's Law, and for example 1is more common than 2. And this can be used to detect falsified data, which will

```python
import numpy as np
from scipy import stats
from os import listdir

files = listdir('/path/to/csvs')

result = {}

for file in files:

    filename = '/path/to/csvs' + file

    data =[]
    with open(filename, 'r') as f:
        for l in f:
            try:
                data.append(int("".join(filter(str.isdigit, l.split(',')[1]))[0]))  # get the first digit of each line
            except Exception:
                continue

    found = [data.count(c)/len(data) for c in range(1, 10)]  # found frequency in the file

    expected = [0.301030, 0.176091, 0.124939, 0.096910, 0.079181, 0.066947, 0.057992, 0.051153, 0.045757]  # Expected frequency by Benford's law

    chisq, p= stats.chisquare(found, f_exp=expected)  # Calculate statistical difference

    result[filename] = chisq

for k in sorted(result, key=result.get):
    print(k, result[k])  # Print filename with their difference from the law, sorted so the one in bottom is the falsified
```

**Expected:** gives us hundreds of CSV files, with each a different flag as their name.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `Dawg2020/Forensics/benford_law_firm.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/Dawg2020/Forensics/benford_law_firm.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
