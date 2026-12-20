# CTF AI/ML - Adversarial ML - Hand-Rolled Keras FGSM via K.gradients (UTCTF 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2C6D5A069A1A2C2B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-ai-ml/adversarial-ml.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/adversarial-ml.md#hand-rolled-keras-fgsm-via-kgradients-utctf-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Face-auth style challenge where the target model is Keras/TF1, inputs are RGB integer arrays (0..255), and the challenge requires a *targeted* misclassification. When foolbox's preprocessing assumptions don't fit (integer pixels, custom loss), roll FGSM by hand with keras.backend.gradients() to get the input-gradient of a task-specific loss, then iteratively step against its sign with eps=1 (integer-pixel safe).

## Concept

Apply the documented Hand-Rolled Keras FGSM via K.gradients (UTCTF 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented Hand-Rolled Keras FGSM via K.gradients (UTCTF 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Face-auth style challenge where the target model is Keras/TF1, inputs are RGB integer arrays (0..255), and the challenge requires a *targeted* misclassification. When foolbox's pre
- Hand-Rolled Keras FGSM via K.gradients (UTCTF 2019)

## Tools

python

## Phases

### analysis: Recognize Hand-Rolled Keras FGSM via K.gradients (UTCTF 2019)

Face-auth style challenge where the target model is Keras/TF1, inputs are RGB integer arrays (0..255), and the challenge requires a *targeted* misclassification. When foolbox's preprocessing assumptions don't fit (integer pixels, custom loss), roll FGSM by hand with keras.backend.gradients() to get the input-gradient of a task-specific loss, then iteratively step against its sign with eps=1 (integer-pixel safe).

### exploitation: Hand-Rolled Keras FGSM via K.gradients (UTCTF 2019)

Apply the documented hand-rolled keras fgsm via k.gradients (utctf 2019) technique with challenge-specific parameters and inspect the result.

```python
import keras, numpy as np
from keras.models import load_model
from keras import backend as K
from PIL import Image

TARGET = 4
eps = 1                       # integer step so pixels stay in uint8 range

model = load_model('model.model')
img = np.asarray(Image.open('img2.png'), dtype='int32')

# one-hot target and symbolic gradient of MSE(target, output) wrt input
t = np.zeros(model.output_shape[-1]); t[TARGET] = 1
grad_op = K.gradients(keras.losses.mean_squared_error(t, model.output),
                      model.input)
sess = K.get_session()

x = img.copy()
while np.argmax(model.predict(x[None, ...])) != TARGET:
    g = sess.run(grad_op, feed_dict={model.input: x[None, ...]})[0][0]
    x = x - np.sign(g * eps)            # descend to minimise loss-to-target
    x = np.clip(x, 0, 255)              # keep valid RGB

Image.fromarray(x.astype('uint8'), 'RGB').save('adv.png')
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-ai-ml/adversarial-ml.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/adversarial-ml.md#hand-rolled-keras-fgsm-via-kgradients-utctf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
