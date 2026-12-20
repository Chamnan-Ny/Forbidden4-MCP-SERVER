# Training an SVM model to detect spam emails

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E49F4253F18F4163`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/misc/medium/choosing-the-right-words/train/train.ipynb
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/misc/medium/choosing-the-right-words/train/train.ipynb
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

Let's start the preprocessing by reading the data Separate the dataset in three parts: Training set Test set Attacking set

## Concept

Let's start the preprocessing by reading the data Separate the dataset in three parts: Training set Test set Attacking set

## Objective

Reproduce the documented solution for Training an SVM model to detect spam emails and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Data preprocessing
- Data preprocessing (command 2)
- From words to numbers
- From words to numbers (command 2)

## Tools

python

## Phases

### analysis: Data preprocessing

Let's start the preprocessing by reading the data Separate the dataset in three parts: Training set Test set Attacking set

```python
df = pd.read_csv('datasets/emails.csv')
x = df.text
y = df.label
```

### analysis: Data preprocessing (command 2)

Let's start the preprocessing by reading the data Separate the dataset in three parts: Training set Test set Attacking set

```python
x_train_val, x_test, y_train_val, y_test = train_test_split(x, y, test_size=0.2, random_state=99, stratify=y)

x_train, x_val, y_train, y_val = train_test_split(x_train_val, y_train_val, test_size=0.2, random_state=99, stratify=y_train_val)
```

### analysis: From words to numbers

To train the SVM we a numerical representation of our emails, for this reason we use TF-IDF to bring them to a more meaningful representation.

```python
clf = make_pipeline(
    TfidfVectorizer(),
    MaxAbsScaler(),
    SGDClassifier(max_iter=1000, tol=1e-3, loss="log_loss")
)
```

### analysis: From words to numbers (command 2)

To train the SVM we a numerical representation of our emails, for this reason we use TF-IDF to bring them to a more meaningful representation.

```python
clf.fit(x_train, y_train)
```

### analysis: From words to numbers (command 3)

To train the SVM we a numerical representation of our emails, for this reason we use TF-IDF to bring them to a more meaningful representation.

```python
clf.predict([x_train[0]])
```

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/misc/medium/choosing-the-right-words/train/train.ipynb`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/misc/medium/choosing-the-right-words/train/train.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
