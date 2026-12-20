# CTF Reverse - Competition-Specific Patterns (Part 3) - TensorFlow DNN Inversion by Inverting Sigmoid Layers (N1CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CBEB500AFF4541F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#tensorflow-dnn-inversion-by-inverting-sigmoid-layers-n1ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Binary implements a 5-layer deep neural network with sigmoid activation. The input (flag characters) is transformed as 1.0/char_value before feeding into the network. Extract weights and biases from the binary, then compute the inverse layer-by-layer: apply inverse-sigmoid, subtract bias, multiply by weight matrix inverse.

## Concept

Apply the documented TensorFlow DNN Inversion by Inverting Sigmoid Layers (N1CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented TensorFlow DNN Inversion by Inverting Sigmoid Layers (N1CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Binary implements a 5-layer deep neural network with sigmoid activation. The input (flag characters) is transformed as 1.0/char_value before feeding into the network. Extract weigh
- TensorFlow DNN Inversion by Inverting Sigmoid Layers (N1CTF 2018)

## Tools

python, numpy

## Phases

### analysis: Recognize TensorFlow DNN Inversion by Inverting Sigmoid Layers (N1CTF 2018)

Binary implements a 5-layer deep neural network with sigmoid activation. The input (flag characters) is transformed as 1.0/char_value before feeding into the network. Extract weights and biases from the binary, then compute the inverse layer-by-layer: apply inverse-sigmoid, subtract bias, multiply by weight matrix inverse.

### exploitation: TensorFlow DNN Inversion by Inverting Sigmoid Layers (N1CTF 2018)

Apply the documented tensorflow dnn inversion by inverting sigmoid layers (n1ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
import numpy as np

def sigmoid_inv(x):
    return -np.log(1.0/x - 1.0)

# Invert layer by layer from output to input
v = target_output
for i in range(num_layers - 1, -1, -1):
    v = np.dot(sigmoid_inv(v) - biases[i], np.linalg.inv(weights[i]))

# Input was 1.0/char, so flag chars are the multiplicative inverse
flag = ''.join(chr(int(round(1.0 / v[j]))) for j in range(len(v)))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#tensorflow-dnn-inversion-by-inverting-sigmoid-layers-n1ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
