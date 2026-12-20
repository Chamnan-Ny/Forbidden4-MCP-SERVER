# Vault CTF Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-282857CF82FF9ED6`
> Repository: jesusgavancho/Machine_Learning_CTF_Challenges
> Original path: Vault_ML_CTF_Challenge/Solution/README.md
> Source: https://github.com/jesusgavancho/Machine_Learning_CTF_Challenges/blob/baad2e0379e74788481b7a2060809b27b90e8c15/Vault_ML_CTF_Challenge/Solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Vault ML CTF Challenge
**Difficulty:** 

## Description

Public vault ml ctf challenge write-up for Vault CTF Solution.

## Concept

Public vault ml ctf challenge write-up for Vault CTF Solution.

## Objective

Reproduce the documented solution for Vault CTF Solution and recover the flag.

## Prerequisites

- Install: pip install tensorflow==2.12.0

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

burpsuite, python, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** HTTP/1.1 200 OK
Server: Werkzeug/2.2.2 Python/3.10.12
Date: Tue, 27 Aug 2024 16:03:46 GMT
Content-Type: application/json
Content-Length: 47
X-Tensorflow-Header: 2.12.0
Connection: close

{"message":"Access Denied","status":"failure"}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** HTTP/1.1 429 TOO MANY REQUESTS
Server: Werkzeug/2.2.2 Python/3.10.12
Date: Thu, 29 Aug 2024 01:16:53 GMT
Content-Type: application/json
Content-Length: 74
Connection: close

{"message":"Too many requests, please try again later.","status":"error"}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
pip install tensorflow==2.12.0
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
import numpy as np
import matplotlib.pyplot as plt
import os
import cv2
import random

from keras.models import load_model

model = load_model("/content/facedetectionmodel_4ds_4.h5")
model.summary()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
Model: "sequential_17"
_________________________________________________________________
 Layer (type)                Output Shape              Param #   
=================================================================
 conv2d_17 (Conv2D)          (None, 86, 106, 150)      7500      
                                                                 
 flatten_17 (Flatten)        (None, 1367400)           0         
                                                                 
 dense_17 (Dense)            (None, 4)                 5469604   
                                                                 
=================================================================
Total params: 5,477,104
Trainable params: 5,477,104
Non-trainable params: 0

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** {"class_name": "Sequential", "config": {"name": "sequential_17", "layers": [{"class_name": "InputLayer", "config": {"batch_input_shape": [null, 92, 112, 1], "dtype": "float32", "sparse": false, "ragged": false, "name": "conv2d_17_input"}}, {"class_name": "Conv2D", "config": {"name": "conv2d_17", "trainable": true, "batch_input_shape": [null, 92, 112, 1], "dtype": "float32", "filters": 150, "kernel_size": [7, 7], "strides": [1, 1], "padding": "valid", "data_format": "channels_last", "dilation_rate": [1, 1], "groups": 1, "activation": "relu", "use_bias": true, "kernel_initializer": {"class_name": "GlorotUniform", "config": {"seed": null}}, "bias_initializer": {"class_name": "Zeros", "config": {}}, "kernel_regularizer": null, "bias_regularizer": null, "activity_regularizer": null, "kernel_constraint": null, "bias_constraint": null}}, {"class_name": "Flatten", "config": {"name": "flatten_17", "trainable": true, "dtype": "float32", "data_format": "channels_last"}}, {"class_name": "Dense", "config": {"name": "dense_17", "trainable": true, "dtype": "float32", "units": 4, "activation": "softmax", "use_bias": true, "kernel_initializer": {"class_name": "GlorotUniform", "config": {"seed": nul

## Source

- Repository: `jesusgavancho/Machine_Learning_CTF_Challenges`
- Path: `Vault_ML_CTF_Challenge/Solution/README.md`
- Commit: `baad2e0379e74788481b7a2060809b27b90e8c15`
- URL: https://github.com/jesusgavancho/Machine_Learning_CTF_Challenges/blob/baad2e0379e74788481b7a2060809b27b90e8c15/Vault_ML_CTF_Challenge/Solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
