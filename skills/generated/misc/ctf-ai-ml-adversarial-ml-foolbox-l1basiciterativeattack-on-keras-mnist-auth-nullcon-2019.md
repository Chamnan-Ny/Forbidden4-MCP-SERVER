---
id: ctf-ai-ml-adversarial-ml-foolbox-l1basiciterativeattack-on-keras-mnist-auth-nullcon-2019
name: CTF AI/ML - Adversarial ML - foolbox L1BasicIterativeAttack on Keras MNIST-Auth (nullcon 2019)
description: A Keras model classifies a 28x28 grayscale "profile" (serialised as a hex blob in a URL) and grants access only when the predicted class matches a target. foolbox wraps the Keras model and runs an L1-bounded iterative attack that finds a sparse, low-magnitude perturbation — ideal for small images and for CTF solvers where you control the full input bitstream.
category: misc
triggers: [foolbox l1basiciterativeattack on keras mnist-auth nullcon 2, encoding, miscellaneous, ctf, adversarial, foolbox, l1basiciterativeattack, keras, mnist-auth, nullcon]
tools: [python, numpy]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-ctf-ai-ml-adversarial-ml-foolbox-l1basiciterativeattack-on
source_type: technique
version: 1.0.0
level: advanced
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF AI/ML - Adversarial ML - foolbox L1BasicIterativeAttack on Keras MNIST-Auth (nullcon 2019)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-ai-ml-adversarial-ml-foolbox-l1basiciterativeattack-on.json` (`TECH-A9CAC7A82DC0F548`)
**Source validation:** `imported`

## When to use

- foolbox L1BasicIterativeAttack on Keras MNIST-Auth (nullcon 2019)
- encoding
- miscellaneous

## Steps

### 1. Recognize foolbox L1BasicIterativeAttack on Keras MNIST-Auth (nullcon 2019)

A Keras model classifies a 28x28 grayscale "profile" (serialised as a hex blob in a URL) and grants access only when the predicted class matches a target. foolbox wraps the Keras model and runs an L1-bounded iterative attack that finds a sparse, low-magnitude perturbation — ideal for small images and for CTF solvers where you control the full input bitstream.

### 2. foolbox L1BasicIterativeAttack on Keras MNIST-Auth (nullcon 2019)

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

## Placeholders to review

`MNIST`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
