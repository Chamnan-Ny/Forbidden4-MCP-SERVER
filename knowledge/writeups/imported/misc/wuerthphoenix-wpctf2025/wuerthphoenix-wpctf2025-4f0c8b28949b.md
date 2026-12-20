# Challenge solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3648E83067240BC`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/misc/medium/choosing-the-right-words/exploit/exploit.ipynb
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/misc/medium/choosing-the-right-words/exploit/exploit.ipynb
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

The goal of this notebook is to provide an example solution to the challenge Choosing the right words. The following method is inspired by the method proposed in the paper Adversarial_Attacks_Against_Machine_Learning_Based_SpamFilters. However, it does not follow it completely and was modified to actually perform a "good words" attack using only spam emails.

## Concept

The goal of this notebook is to provide an example solution to the challenge Choosing the right words. The following method is inspired by the method proposed in the paper Adversarial_Attacks_Against_Machine_Learning_Based_SpamFilters. However, it does not follow it completely and was modified to actually perform a "good words" attack using only spam emails.

## Objective

Reproduce the documented solution for Challenge solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Libraries
- Libraries (command 2)
- Libraries (command 3)

## Tools

python

## Phases

### analysis: Libraries

We start by importing the libraries used, mainly scikit-learn and pandas, plus requests to submit automatically the answer We then define the target host of the challenge We then define the two functions used to perform a projcted gradient attack and desume then the best words that we can then use to trick the classifier. The main idea is the following: The function pgd_attack performs the projected gradient attack. The steps are the following: It re-uses the model to compute the TF-IDF represen

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
import requests
```

### analysis: Libraries (command 2)

We start by importing the libraries used, mainly scikit-learn and pandas, plus requests to submit automatically the answer We then define the target host of the challenge We then define the two functions used to perform a projcted gradient attack and desume then the best words that we can then use to trick the classifier. The main idea is the following: The function pgd_attack performs the projected gradient attack. The steps are the following: It re-uses the model to compute the TF-IDF represen

```python
CHALLENGE_HOST = 'http://localhost:8000'
```

### analysis: Libraries (command 3)

We start by importing the libraries used, mainly scikit-learn and pandas, plus requests to submit automatically the answer We then define the target host of the challenge We then define the two functions used to perform a projcted gradient attack and desume then the best words that we can then use to trick the classifier. The main idea is the following: The function pgd_attack performs the projected gradient attack. The steps are the following: It re-uses the model to compute the TF-IDF represen

```python
def pgd_attack(
    clf_pipeline,
    X,
    nb_attack=20,
    dmax=1.0,
    step_size=0.1,
    max_iter=100
):
    # Exctract components from the pipeline
    tf_idf_transformer = clf_pipeline.named_steps['tfidfvectorizer']
    scaler = clf_pipeline.named_steps['maxabsscaler']
    clf = clf_pipeline.named_steps['sgdclassifier']

    # Preprocess the data
    X_tfidf = tf_idf_transformer.transform(X)
    X_scaled = scaler.transform(X_tfidf)

    # Get model parameters
    w = clf.coef_[0]
    b = clf.intercept_[0]

    # Randomly select samples to attack
    selected_idxs = np.random.choice(X.shape[0], size=nb_attack, replace=False)

    successes = 0
    results = []

    # Perform PGD attack
    for i in selected_idxs:
        x0 = X_scaled[i].toarray().flatten()
        y0 = 1
        x_adv = x0.copy()

        # PGD iterations
        for it in range(max_iter):
            # Compute gradient
            margin_raw = np.dot(w, x_adv.T) + b
            sigmoid = 1 / (1 + np.exp(-y0 * margin_raw))
            grad = (sigmoid - 1) * (-y0 * w)
            
            # Gradient step
            x_adv = x_adv - step_size * grad

            # Project to L2 ball
            delta = x_adv - x0
            norm = np.linalg.norm(delta, ord=2)

            # If outside the ball, project back
            if norm > dmax:
                delta = delta / norm * dmax
                x_adv = x0 + delta

            # Clip to valid range
            x_adv = np.clip(x_adv, 0.0, 1.0)

        # Check if attack was successful
        pred_scaled = clf.predict([x_adv])[0]

        score_orig = np.dot(w, x0) + b
        score_adv = np.dot(w, x_adv) + b
        print(f"Margin: {score_orig:.4f} → {score_adv:.4f}")
        print(f"Original: 1 -> Adv: {pred_scaled}")

        # If attack was successful, log the results
        if pred_scaled != 1:
            successes += 1
            delta_tfidf = scaler.inverse_transform(x_adv.reshape(1, -1)) - scaler.inverse_transform(x0.reshape(1, -1))
            results.append(delta_tfidf.flatten())

    print(f"Total attacks: {nb_attack}, Successful attacks: {successes}")
    print(f"PGD attack success rate: {successes / nb_attack:.2f}")

    return np.vstack(results), successes
```

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/misc/medium/choosing-the-right-words/exploit/exploit.ipynb`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/misc/medium/choosing-the-right-words/exploit/exploit.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
