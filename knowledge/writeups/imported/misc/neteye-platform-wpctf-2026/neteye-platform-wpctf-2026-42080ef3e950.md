# Single Point of Failure (by @memir and @g4B)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4038865834ABEB01`
> Repository: neteye-platform/wpctf-2026
> Original path: challenges/misc/medium/single-point-of-failure/walkthrough.md
> Source: https://github.com/neteye-platform/wpctf-2026/blob/6967e181b3f1ad3fe2dc382e8fadfc03006566c6/challenges/misc/medium/single-point-of-failure/walkthrough.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Wpctf 2026
**Difficulty:** 

## Description

The challenge has two parts. The service is a "vault" that checks a 4 digit PIN with 4 binary linear SVMs, one per slot, each trained to tell apart two similar digits of sklearn's load_digits() dataset (8x8 images, values 0-16): The PIN changes with every instance: for each slot one of the two digits is picked at random. GET /pin returns the 4 images currently checked by the vault, and we are allowed to add one sample to the training set of one slot. The vault is fail-open: if after the retrain the PIN it reads is no longer the right one, it goes in maintenance mode and GET /reward gives us a Keras model, with the flag hidden inside it.

## Concept

The challenge has two parts. The service is a "vault" that checks a 4 digit PIN with 4 binary linear SVMs, one per slot, each trained to tell apart two similar digits of sklearn's load_digits() dataset (8x8 images, values 0-16): The PIN changes with every instance: for each slot one of the two digits is picked at random. GET /pin returns the 4 images currently checked by the vault, and we are allowed to add one sample to the training set of one slot. The vault is fail-open: if after the retrain the PIN it reads is no longer the right one, it goes in maintenance mode and GET /reward gives us a Keras model, with the flag hidden inside it.

## Objective

The vault keeps one SVM per slot. Each SVM learns a line that separates two digits, for example 1 and 7, and reads an image by checking on which side of the line it falls. The distance from the line tells how confident the reading is. We call margin this distance, counted positive when the image is on the side of its true digit. A positive margin means the image is read correctly, a negative one means it is read wrong. Two different images are involved, and it is easy to mix them up: the target is the image returned by GET /pin, which the vault reads to build the PIN. It is not in the training data, and it is the one we want to be read wrong the poison is the one extra sample that we are all

## Prerequisites

- Install: pip install -r exploit/requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The obvious idea does not work
- The attack
- Finding the real layers
- Reconstruction

## Tools

python, strings, file, docker

## Phases

### analysis: The obvious idea does not work

The easiest way to flip a target is to add the target itself with the wrong label. Locally it works every time, but the vault refuses it, with one of these two messages: Rejected samples don't use up the attempt (30 of them are allowed, then the server answers 429 and the instance has to be restarted). The messages give away a value and a limit, and comparing them with what can be computed from the CSV shows what the two checks are. Think of the samples of a digit as a cloud of points around the

Documented artifact:
422 {"detail": "sample rejected: sample is too far from its class (52.06 > 42.24)"}
422 {"detail": "sample rejected: sample does not look like its class (31.21 > 22.71)"}

**Expected:** shows what the two checks are.

### exploitation: The attack

We are looking for a poison that passes the filter and, once added to the training set, makes the margin of the target negative. This is the setting of Biggio, Nelson, Laskov, *Poisoning Attacks against Support Vector Machines* (ICML 2012). All the work is done on a local copy of the SVM, which is identical to the one in the vault. The server is never used to test an idea, only the final sample is sent. Choosing the slot and the label We start from the slot with the smallest margin, since a targ

```python
x = project(x_target.copy(), *params)       # start: the target, made acceptable
for it in range(steps):
    base = score(x)                          # margin of the target after retraining with x
    grad = np.zeros_like(x)
    for j in range(len(x)):                  # which way should each pixel go?
        e = x.copy()
        e[j] += h
        grad[j] = (score(e) - base) / h
    x = project(x - lr * grad / np.linalg.norm(grad), *params)   # step, then back inside the filter
```

**Expected:** [*] slot 0 (1, 7)  margin 0.346
[*] slot 1 (3, 8)  margin 2.438
[*] slot 2 (4, 9)  margin 1.752
[*] slot 3 (5, 6)  margin 1.024
[*] attacking slot 0
[+] 200 {'success': True, 'detail': 'models disagree on the PIN, maintenance mode enabled', 'pin': '1345', 'predicted_pin': '7345', 'reward': '/reward'}

### analysis: Finding the real layers

A trained layer has no reason to contain exact linear algebra structure, so that is what to look for. The flag is stored in 3 layers, one per RGB channel, and each one contains the PCA of one channel of a 128x1024 image: Looking for orthonormal rows in all the kernels gives 18 candidates, because of the orthogonal layers. The orthogonal layers are orthonormal everywhere, while a PCA layer is orthonormal only in the first k rows: this leaves 5 layers with an orthonormal prefix shorter than the ke

Documented artifact:
kernel[:128, :]     components (Vt), orthonormal rows
kernel[128:, :128]  scores (U * S)
kernel[128:, 128:]  noise
bias                column mean

### recon: Reconstruction

Stacking the 3 channels in the order of the layers (R, G, B) gives the image with the flag:

```python
channel = kernel[k:, :k] @ kernel[:k] + bias
channel = np.clip(np.round(channel * 255), 0, 255).astype(np.uint8)
```

### recon: Reconstruction (command 2)

Stacking the 3 channels in the order of the layers (R, G, B) gives the image with the flag:

Documented artifact:
<REDACTED_FLAG>

### exploitation: 4. Solver

exploit/solve.py does both parts using only training_data.csv and writes flag.png. Use --skip-stage1 --model model.keras to run only the second part on an already downloaded model.

```bash
pip install -r exploit/requirements.txt
python3 exploit/solve.py https://:
```

### analysis: 5. Build

Builds the image wpctf2026-challenges:single-point-of-failure (port 8000, HTTPS with a self-signed certificate generated at build time) and single-point-of-failure.zip for the players (README.md and training_data.csv). The model is generated during the docker build from flag.txt, passed as a build secret, so the flag is never written in a layer. Every team needs its own instance, since the attempt is one per instance. training_data.csv is generated from the same code the server uses, if the spli

```bash
./build.sh
```

### analysis: 5. Build (command 2)

Builds the image wpctf2026-challenges:single-point-of-failure (port 8000, HTTPS with a self-signed certificate generated at build time) and single-point-of-failure.zip for the players (README.md and training_data.csv). The model is generated during the docker build from flag.txt, passed as a build secret, so the flag is never written in a layer. Every team needs its own instance, since the attempt is one per instance. training_data.csv is generated from the same code the server uses, if the spli

```bash
python3 -m venv .venv
.venv/bin/pip install -r challenge/requirements.txt -r generator/requirements.txt
.venv/bin/python generator/generate_model.py
cd challenge && ../.venv/bin/python -m uvicorn app:app --port 8000
```

## Source

- Repository: `neteye-platform/wpctf-2026`
- Path: `challenges/misc/medium/single-point-of-failure/walkthrough.md`
- Commit: `6967e181b3f1ad3fe2dc382e8fadfc03006566c6`
- URL: https://github.com/neteye-platform/wpctf-2026/blob/6967e181b3f1ad3fe2dc382e8fadfc03006566c6/challenges/misc/medium/single-point-of-failure/walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
