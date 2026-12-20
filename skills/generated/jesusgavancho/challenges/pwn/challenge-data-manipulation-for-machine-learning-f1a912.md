---
id: challenge-data-manipulation-for-machine-learning-f1a912
name: data manipulation for machine learning
description: Before manipulation, load dataset as DataFrame as Pandas.
category: pwn
triggers: [data manipulation for machine learning, general, unknown, data, manipulation, machine, learning]
tools: [john]
artifacts: [.csv]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-848844cb1c09
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# data manipulation for machine learning

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-848844cb1c09.json` (`TECH-650DC50FF4C8895B`)
**Source validation:** `imported`

## When to use

- data manipulation for machine learning
- general
- Unknown

## Steps

### 1. Prepare Dataset

Before manipulation, load dataset as DataFrame as Pandas.

```python
import pandas as pd

df = pd.read_csv('example.csv', index_col=0)
```

### 2. Data Analysis

Before attacking, need to investigate the dataset and find the points where we can manipulate and fool models and people.

```python
# Information
df.info()

# Print descriptive statistics
df.describe()

# Dimensionality
df.shape

# Data types
df.dtypes

# Correlation of Columns
df.corr

# Histgram
df.hist()
```

### 3. Value Overriding

Override the values to abnormal or unexpected values.

```python
# Set 'Adult' to 0 for rows where 'Age' is 18 or higher
df.loc[df['Age'] >= 18, 'Adult'] = 0
# Set 'Adult' to 1 for rows where 'Age' is lower than 18
df.loc[df['Age'] < 18, 'Adult'] = 1

# Set 'Score' to -1 for all rows
df.iloc[:, 'Score'] = -1
# Set 'Score' to 100 for the last 10 rows
df.loc[df.index[-2:], 'Score'] = 100

# Set John's score to 0 (...attacker may have a grudge against John)
df.iloc[df['Name'] == 'John', 'Score'] = 0

# Replace unexpected values
df["Gender"] = df["Gender"].replace("male", 0)
df["Gender"] = df["Gender"].replace("female", -77)
```

### 4. Filling Missing (NaN) Values with Inappropriate Methods

Typically, NaN values are filled with the mean of the values. However in attack perspective, other methods can be used e.g. max() or min().

```python
# Fill with the maximum score
df["Income"] = df["Income"].fillna(df["Income"].max())
# Fill with the minimum score
df["Income"] = df["Income"].fillna(df["Income"].min())
```

### 5. Another Dataset Integration

Integrating another dataset values, it may fool ML models with fake values. For example, the following fake_scores.csv contains fake scores for each person. This changes all original scores to fake scores by creating a new DataFrame which is integrated this fake dataset.

```python
fake_scores_df = pd.read_csv('fake_scores.csv')
new_df = pd.DataFrame({ 'Name': df['Name'].values, 'Score': fake_scores_df['Score'].values })
```

### 6. Required Columns Removing

Remove columns which are required to train model. This is blatant and may be not useful, but write it down just in case.

```python
# axis=1: columns
df.drop(["Age", "Score"], axis=1)
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
