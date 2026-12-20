# CTF AI/ML - Adversarial ML - foolbox L1BasicIterativeAttack on Keras MNIST-Auth (nullcon 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A9CAC7A82DC0F548`
> Repository: ljagiello/ctf-skills
> Original path: ctf-ai-ml/adversarial-ml.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/adversarial-ml.md#foolbox-l1basiciterativeattack-on-keras-mnist-auth-nullcon-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A Keras model classifies a 28x28 grayscale "profile" (serialised as a hex blob in a URL) and grants access only when the predicted class matches a target. foolbox wraps the Keras model and runs an L1-bounded iterative attack that finds a sparse, low-magnitude perturbation — ideal for small images and for CTF solvers where you control the full input bitstream.

## Concept

Apply the documented foolbox L1BasicIterativeAttack on Keras MNIST-Auth (nullcon 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented foolbox L1BasicIterativeAttack on Keras MNIST-Auth (nullcon 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A Keras model classifies a 28x28 grayscale "profile" (serialised as a hex blob in a URL) and grants access only when the predicted class matches a target. foolbox wraps the Keras m
- foolbox L1BasicIterativeAttack on Keras MNIST-Auth (nullcon 2019)

## Tools

python, numpy

## Phases

### analysis: Recognize foolbox L1BasicIterativeAttack on Keras MNIST-Auth (nullcon 2019)

A Keras model classifies a 28x28 grayscale "profile" (serialised as a hex blob in a URL) and grants access only when the predicted class matches a target. foolbox wraps the Keras model and runs an L1-bounded iterative attack that finds a sparse, low-magnitude perturbation — ideal for small images and for CTF solvers where you control the full input bitstream.

### exploitation: foolbox L1BasicIterativeAttack on Keras MNIST-Auth (nullcon 2019)

Apply the documented foolbox l1basiciterativeattack on keras mnist-auth (nullcon 2019) technique with challenge-specific parameters and inspect the result.

```python
# pip install foolbox==2.4.0 keras==2.3.1 tensorflow==1.15
import numpy as np
import foolbox
from keras.models import load_model

model = load_model('auth.h5')                              # 10-class MNIST-like
fmodel = foolbox.models.KerasModel(model,
                                   bounds=(0, 255),
                                   preprocessing=(0, 255))  # divide by 255

attack = foolbox.attacks.L1BasicIterativeAttack(fmodel)

target_class = 0
start = (np.random.rand(28, 28, 1) * 255).astype('float32')
adv = attack(start, target_class)                           # returns adv image
assert np.argmax(model.predict(adv[None, ...])) == target_class

# Serialize in the challenge's hex-string format
profile = ''.join('0x%02x' % int(v) for v in adv.ravel())
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-ai-ml/adversarial-ml.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/adversarial-ml.md#foolbox-l1basiciterativeattack-on-keras-mnist-auth-nullcon-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
