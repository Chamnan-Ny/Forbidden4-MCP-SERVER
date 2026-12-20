# Mechanistic-Interpretability-Guided Adversarial Attacks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F5E69313E1FF48F0`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-Mechanistic-Interpretability-Adversarial-Attacks.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Mechanistic-Interpretability-Adversarial-Attacks.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

An under-parameterised activation space can encode more semantic features than it has dimensions by assigning features to non-orthogonal vectors. Consequently, an activated feature also projects onto other feature directions. Training can compensate for combinations seen in-distribution, but an unusual combination of otherwise valid features may add constructively in the direction of a target feature that is absent from the input.[[1]](#references)[[2]](#references) For feature vectors v_i ∈ R^D, activations a_i, and target t, the following magnitude is useful for finding candidate combinations:[[1]](#references) This is only a screening heuristic. An exploit must retain the signs and magnit

## Concept

An under-parameterised activation space can encode more semantic features than it has dimensions by assigning features to non-orthogonal vectors. Consequently, an activated feature also projects onto other feature directions. Training can compensate for combinations seen in-distribution, but an unusual combination of otherwise valid features may add constructively in the direction of a target feature that is absent from the input.[[1]](#references)[[2]](#references) For feature vectors v_i ∈ R^D, activations a_i, and target t, the following magnitude is useful for finding candidate combinations:[[1]](#references) This is only a screening heuristic. An exploit must retain the signs and magnit

## Objective

Reproduce the documented solution for Mechanistic-Interpretability-Guided Adversarial Attacks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Superposition as an attack surface
- White-box attack workflow
- Demonstrated toy-model attack

## Tools

python

## Phases

### exploitation: Superposition as an attack surface

An under-parameterised activation space can encode more semantic features than it has dimensions by assigning features to non-orthogonal vectors. Consequently, an activated feature also projects onto other feature directions. Training can compensate for combinations seen in-distribution, but an unusual combination of otherwise valid features may add constructively in the direction of a target feature that is absent from the input.[[1]](#references)[[2]](#references) For feature vectors v_i ∈ R^D

**Expected:** I_t = Σ_i≠t |a_i (v_i · v_t) / ||v_t|| |
candidate condition: I_t > max(a)

### exploitation: White-box attack workflow

A practical assessment can use a model bottleneck, a sparse autoencoder (SAE), or another interpretable feature dictionary. The objective is not merely to change the final class: it is to make reconstruction introduce a chosen internal feature that was not active before compression. The proposed workflow is:[[1]](#references) 1. Recover feature directions: extract the relevant encoder/decoder vectors, remove dead features, and map active directions to concepts using maximally activating samples

```python
import numpy as np

norm = np.linalg.norm(W_dec, axis=1, keepdims=True)
unit = W_dec / np.clip(norm, 1e-12, None)
cosine = unit @ unit.T
np.fill_diagonal(cosine, 0.0)

target = 42
signed = activations * (W_dec @ W_dec[target])
signed[target] = -np.inf
order = np.argsort(signed)[::-1]
print([(int(i), float(signed[i]), float(cosine[i, target]))
       for i in order[:20] if signed[i] > 0])
```

### exploitation: Demonstrated toy-model attack

The proof of concept used a deliberately interpretable MNIST classifier with two branches. A sparse 128-dimensional ReLU feature vector was classified directly in one branch and compressed into a two-dimensional superposition space in the other; the same classifier processed both the original and reconstructed features.[[1]](#references) Two feature directions associated with 3/0-like shapes geometrically enclosed class-5 directions. Adding their maximally activating images made those contributo

**Expected:** h       = ReLU(MLP(x))
z       = W_enc h
h_hat   = ReLU(W_enc^T z + b)
y_plain = C(h)
y_super = C(h_hat)

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-Mechanistic-Interpretability-Adversarial-Attacks.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Mechanistic-Interpretability-Adversarial-Attacks.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
