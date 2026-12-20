# National Conservation Data Science Team

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3E9BD06BD8E5C80D`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/TryHackMe/Weasel/datasci-team/.ipynb_checkpoints/weasel-checkpoint.ipynb
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/Weasel/datasci-team/.ipynb_checkpoints/weasel-checkpoint.ipynb
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

The mountain weasel, also known as the pale weasel, Altai weasel or solongoi, primarily lives in high-altitude environments, as well as rocky tundra and grassy woodlands. This weasel rests in rock crevices, tree trunks, and abandoned burrows of other animals or the animals it previously hunted. Conservation status: Near Threatened (Population decreasing) Gestation period: 40 days Higher classification: Weasel Length: 9.6 in. (Adult) Mass: 6.4 oz (Adult) Rank: Species Scientific name: Mustela altaica

## Concept

The mountain weasel, also known as the pale weasel, Altai weasel or solongoi, primarily lives in high-altitude environments, as well as rocky tundra and grassy woodlands. This weasel rests in rock crevices, tree trunks, and abandoned burrows of other animals or the animals it previously hunted. Conservation status: Near Threatened (Population decreasing) Gestation period: 40 days Higher classification: Weasel Length: 9.6 in. (Adult) Mass: 6.4 oz (Adult) Rank: Species Scientific name: Mustela altaica

## Objective

Reproduce the documented solution for National Conservation Data Science Team and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- About
- About (command 2)
- About (command 3)

## Tools

python

## Phases

### analysis: About

The mountain weasel, also known as the pale weasel, Altai weasel or solongoi, primarily lives in high-altitude environments, as well as rocky tundra and grassy woodlands. This weasel rests in rock crevices, tree trunks, and abandoned burrows of other animals or the animals it previously hunted. Conservation status: Near Threatened (Population decreasing) Gestation period: 40 days Higher classification: Weasel Length: 9.6 in. (Adult) Mass: 6.4 oz (Adult) Rank: Species Scientific name: Mustela alt

```python
import csv
with open('Long-Tailed_Weasel_Range_-_CWHR_M157_[ds1940].csv', "r") as f:
    weaseldata = csv.reader(f, delimiter=" ")
    for row in weaseldata:
        print(row)
```

### analysis: About (command 2)

The mountain weasel, also known as the pale weasel, Altai weasel or solongoi, primarily lives in high-altitude environments, as well as rocky tundra and grassy woodlands. This weasel rests in rock crevices, tree trunks, and abandoned burrows of other animals or the animals it previously hunted. Conservation status: Near Threatened (Population decreasing) Gestation period: 40 days Higher classification: Weasel Length: 9.6 in. (Adult) Mass: 6.4 oz (Adult) Rank: Species Scientific name: Mustela alt

```python
import pandas as pd
import numpy as np

data=np.random.randn(1000)

N=len(data)

df=pd.DataFrame(
    {"name":data,
     "num":np.arange(N),
     "score":np.random.randint(40,100,
                               size=N),
     "weight":np.random.uniform(50,70,
                                size=N)},
    columns=["num","name","score","weight"])

df["name"]=df["name"].astype("category")
df.name
```

### analysis: About (command 2)

The mountain weasel, also known as the pale weasel, Altai weasel or solongoi, primarily lives in high-altitude environments, as well as rocky tundra and grassy woodlands. This weasel rests in rock crevices, tree trunks, and abandoned burrows of other animals or the animals it previously hunted. Conservation status: Near Threatened (Population decreasing) Gestation period: 40 days Higher classification: Weasel Length: 9.6 in. (Adult) Mass: 6.4 oz (Adult) Rank: Species Scientific name: Mustela alt

```python
import pandas as pd
import numpy as np

# Set data frame

data=np.random.randn(1000)
```

### analysis: About (command 3)

The mountain weasel, also known as the pale weasel, Altai weasel or solongoi, primarily lives in high-altitude environments, as well as rocky tundra and grassy woodlands. This weasel rests in rock crevices, tree trunks, and abandoned burrows of other animals or the animals it previously hunted. Conservation status: Near Threatened (Population decreasing) Gestation period: 40 days Higher classification: Weasel Length: 9.6 in. (Adult) Mass: 6.4 oz (Adult) Rank: Species Scientific name: Mustela alt

```python
N=len(data)
```

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/TryHackMe/Weasel/datasci-team/.ipynb_checkpoints/weasel-checkpoint.ipynb`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/Weasel/datasci-team/.ipynb_checkpoints/weasel-checkpoint.ipynb
- Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/Weasel/datasci-team/weasel.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
