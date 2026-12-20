# CTF AI/ML - Model Attacks - Model Extraction via Query API

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04FC9C1060BEF854`
> Repository: ljagiello/ctf-skills
> Original path: ctf-ai-ml/model-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/model-attacks.md#model-extraction-via-query-api
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A challenge exposes a model via an API endpoint. By sending carefully crafted inputs and observing outputs (predictions, confidence scores, logits), you can reconstruct the model's parameters or decision boundary. This is especially effective against simple models (linear, decision tree, small neural networks).

## Concept

Apply the documented Model Extraction via Query API technique when a challenge shows the same pattern.

## Objective

Apply the documented Model Extraction via Query API technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A challenge exposes a model via an API endpoint. By sending carefully crafted inputs and observing outputs (predictions, confidence scores, logits), you can reconstruct the model's
- Model Extraction via Query API

## Tools

python, numpy

## Phases

### analysis: Recognize Model Extraction via Query API

A challenge exposes a model via an API endpoint. By sending carefully crafted inputs and observing outputs (predictions, confidence scores, logits), you can reconstruct the model's parameters or decision boundary. This is especially effective against simple models (linear, decision tree, small neural networks).

### exploitation: Model Extraction via Query API

Apply the documented model extraction via query api technique with challenge-specific parameters and inspect the result.

```python
import numpy as np
import requests
from sklearn.linear_model import LogisticRegression

API_URL = "http://challenge:8080/predict"

def query_model(x):
    """Send input to model API and get prediction/confidence."""
    resp = requests.post(API_URL, json={"input": x.tolist()})
    return resp.json()  # e.g., {"class": 1, "confidence": 0.87}

# Strategy 1: Decision boundary mapping for 2D models
# Sample a grid of points to map the decision boundary
xs = np.linspace(-5, 5, 100)
ys = np.linspace(-5, 5, 100)
X_grid = np.array([[x, y] for x in xs for y in ys])
labels = []
confidences = []

for point in X_grid:
    result = query_model(point)
    labels.append(result["class"])
    confidences.append(result["confidence"])

labels = np.array(labels)
confidences = np.array(confidences)

# Fit a surrogate model to the extracted labels
surrogate = LogisticRegression()
surrogate.fit(X_grid, labels)
print(f"Extracted weights: {surrogate.coef_}")
print(f"Extracted bias: {surrogate.intercept_}")

# Strategy 2: Exact weight extraction for linear models
# For a linear model f(x) = sigmoid(w*x + b), query with basis vectors
dim = 10  # input dimensionality
weights = np.zeros(dim)
# Query with zero vector to get bias term
base_result = query_model(np.zeros(dim))
base_logit = np.log(base_result["confidence"] / (1 - base_result["confidence"]))

for i in range(dim):
    e_i = np.zeros(dim)
    e_i[i] = 1.0
    result = query_model(e_i)
    logit = np.log(result["confidence"] / (1 - result["confidence"]))
    weights[i] = logit - base_logit

print(f"Extracted weights: {weights}")
print(f"Extracted bias: {base_logit}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-ai-ml/model-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/model-attacks.md#model-extraction-via-query-api

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
