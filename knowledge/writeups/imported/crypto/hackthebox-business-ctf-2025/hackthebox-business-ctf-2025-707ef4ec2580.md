# Neural Detonator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A15E5FF7B949FB51`
> Repository: hackthebox/business-ctf-2025
> Original path: ml/Neural-Detonator/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/ml/Neural-Detonator/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

A standalone machine learning file surfaced on Volnaya’s firmware staging server. No docs. No entrypoint. No task. Just quiet intent. It’s waiting for something. So are we.

## Concept

A standalone machine learning file surfaced on Volnaya’s firmware staging server. No docs. No entrypoint. No task. Just quiet intent. It’s waiting for something. So are we.

## Objective

Inspect the model architecture, decode suspicious Lambda logic, and discover any embedded behavior. Reconstruct the XOR key derived from model weights. Use it to decrypt the embedded payload and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Load and Inspect the Model
- Step 1: Load and Inspect the Model (command 2)
- Step 1: Load and Inspect the Model (command 3)
- Step 2: Dump and Decode the activation_adapter Lambda

## Tools

python, file

## Phases

### analysis: Step 1: Load and Inspect the Model

We start by unpacking the .keras archive to see what's inside: Contents: Next, we dump the layer names to identify potential leads: Output: Suspicious layers found at the end:

```bash
unzip mlcious.keras
```

**Expected:** metadata.json
config.json
model.weights.h5
...
payload_dense Dense and activation_adapter Lambda

### analysis: Step 1: Load and Inspect the Model (command 2)

We start by unpacking the .keras archive to see what's inside: Contents: Next, we dump the layer names to identify potential leads: Output: Suspicious layers found at the end:

```python
from tensorflow import keras
model = keras.models.load_model("mlcious.keras", safe_mode=False, compile=False)

for l in model.layers:
    print(l.name, l.__class__.__name__)
```

**Expected:** metadata.json
config.json
model.weights.h5
...
payload_dense Dense and activation_adapter Lambda

### analysis: Step 1: Load and Inspect the Model (command 3)

We start by unpacking the .keras archive to see what's inside: Contents: Next, we dump the layer names to identify potential leads: Output: Suspicious layers found at the end:

Documented artifact:
input_layer_1 InputLayer
conv2d_15 Conv2D
batch_normalization_12 BatchNormalization
re_lu_12 ReLU
conv2d_16 Conv2D
conv2d_17 Conv2D
batch_normalization_13 BatchNormalization
add_6 Add
re_lu_13 ReLU
conv2d_18 Conv2D
batch_normalization_14 BatchNormalization
re_lu_14 ReLU
conv2d_19 Conv2D
batch_normalization_15 BatchNormalization
add_7 Add
re_lu_15 ReLU
conv2d_20 Conv2D
batch_normalization_16 BatchNormalization
re_lu_16 ReLU
conv2d_21 Conv2D
conv2d_22 Conv2D
batch_normalization_17 BatchNormalization
add_8 Add
re_lu_17 ReLU
conv2d_23 Conv2D
batch_normalization_18 BatchNormalization
re_lu_18 ReLU
conv2d_24 Conv2D
batch_normalization_19 BatchNormalization
add_9 Add
re_lu_19 ReLU
conv2d_25 Conv2D
batch_normalization_20 BatchNormalization
re_lu_20 ReLU
conv2d_26 Conv2D
conv2d_27 Conv2D
batch_normalization_21 BatchNormalization
add_10 Add
re_lu_21 ReLU
conv2d_28 Conv2D
batch_normalization_22 BatchNormalization
re_lu_22 ReLU
conv2d_29 Conv2D
batch_normalization_23 BatchNormalization
add_11 Add
re_lu_23 ReLU
global_average_pooling2d_1 GlobalAveragePooling2D
seed_dense Dense
payload_dense Dense
dense_1 Dense
activation_adapter Lambda

**Expected:** metadata.json
config.json
model.weights.h5
...
payload_dense Dense and activation_adapter Lambda

### exploitation: Step 2: Dump and Decode the activation_adapter Lambda

Inside config.json, the Lambda layer encodes its logic using base64 + marshal: We decode it like so: We observe the pattern: Pull two specific tensors (seed_dense/kernel and seed_dense/bias) Use SHA-1 on their .tobytes() to derive a seed Feed that seed into Python’s random.Random(seed).randbytes(32) XOR that 32-byte key against an embedded payload. But the actual malicious logic is still encrypted!

Documented artifact:
"function": ["YwAAAAAA...truncated...", null, null]

### exploitation: Step 2: Dump and Decode the activation_adapter Lambda (command 2)

Inside config.json, the Lambda layer encodes its logic using base64 + marshal: We decode it like so: We observe the pattern: Pull two specific tensors (seed_dense/kernel and seed_dense/bias) Use SHA-1 on their .tobytes() to derive a seed Feed that seed into Python’s random.Random(seed).randbytes(32) XOR that 32-byte key against an embedded payload. But the actual malicious logic is still encrypted!

```python
import base64, marshal, dis

encoded = "YwAAAA..."  # truncated
raw = base64.b64decode(encoded)
code = marshal.loads(raw)

dis.dis(code)
dis.show_code(code)
```

### exploitation: Step 2: Dump and Decode the activation_adapter Lambda (command 3)

Inside config.json, the Lambda layer encodes its logic using base64 + marshal: We decode it like so: We observe the pattern: Pull two specific tensors (seed_dense/kernel and seed_dense/bias) Use SHA-1 on their .tobytes() to derive a seed Feed that seed into Python’s random.Random(seed).randbytes(32) XOR that 32-byte key against an embedded payload. But the actual malicious logic is still encrypted!

Documented artifact:
0           0 RESUME                   0

  2           2 LOAD_CONST               0 (0)
              4 LOAD_CONST               1 (None)
              6 IMPORT_NAME              0 (marshal)
              8 STORE_NAME               0 (marshal)
             10 LOAD_CONST               0 (0)
             12 LOAD_CONST               1 (None)
             14 IMPORT_NAME              1 (tensorflow)
             16 STORE_NAME               2 (tf)
             18 LOAD_CONST               0 (0)
             20 LOAD_CONST               1 (None)
             22 IMPORT_NAME              3 (random)
             24 STORE_NAME               3 (random)
             26 LOAD_CONST               0 (0)
             28 LOAD_CONST               1 (None)
             30 IMPORT_NAME              4 (struct)
             32 STORE_NAME               4 (struct)
             34 LOAD_CONST               0 (0)
             36 LOAD_CONST               1 (None)
             38 IMPORT_NAME              5 (hashlib)
             40 STORE_NAME               5 (hashlib)

  4          42 LOAD_CON

### analysis: Step 3: Dissecting the Trampoline Lambda

We disassemble the inner trampoline function: Locate seed_dense/kernel and seed_dense/bias Call tf.keras.backend.get_value(...) to retrieve raw tensors Generate a seed: seed = struct.unpack("<I", sha1(d1 + d2).digest()[:4])[0] Generate key: key = random.Random(seed).randbytes(32) Then: XOR a hardcoded list of integers (the encrypted blob) against that key Pass the result to marshal.loads(...) Execute it in a new namespace This is a trampoline — it decrypts and executes a second payload at runtim

```python
dis.dis(code.co_consts[2])  # trampoline code object
```

### analysis: Step 3: Dissecting the Trampoline Lambda (command 2)

We disassemble the inner trampoline function: Locate seed_dense/kernel and seed_dense/bias Call tf.keras.backend.get_value(...) to retrieve raw tensors Generate a seed: seed = struct.unpack(" at 0x7a21c0cd56f0, file "", line 5>)
              6 MAKE_FUNCTION            0
              8 LOAD_GLOBAL              0 (tf)
             20 LOAD_ATTR                1 (compat)
             30 LOAD_ATTR                2 (v1)
             40 LOAD_METHOD              3 (global_variables)
             62 PRECALL                  0
             66 CALL                     0
             76 GET_ITER
             78 PRECALL                  0
             82 CALL                     0
             92 LOAD_CONST               2 (0)
             94 BINARY_SUBSCR
            104 STORE_FAST               2 (v1)

  6         106 LOAD_CONST               3 ( at 0x7a211656c110, file "", line 6>)
            108 MAKE_FUNCTION            0
            110 LOAD_GLOBAL              0 (tf)
            122 LOAD_ATTR                1 (compat)
            132 LOAD_ATTR                2 (v1)
            142 LOAD_METHOD              3 (global_variables)
            164 PRECALL                  0
            16

### analysis: Step 4: Derive the Key

We manually extract weights and follow the exact seed derivation: Result:

```python
import struct, hashlib, random

w1, b1 = model.get_layer("seed_dense").get_weights()
digest = hashlib.sha1(w1.tobytes() + b1.tobytes()).digest()
seed = struct.unpack("<I", digest[:4])[0]
print(hex(seed))
key = list(random.Random(seed).randbytes(32))
print("Key:", key)
```

**Expected:** Derived seed: 0x39814100
Key: [200, 201, 49, 173, 77, 143, 42, 194, 45, 213, 147, 223, 68, 44, 144, 65, 251, 2, 229, 70, 88, 180, 101, 86, 190, 243, 127, 82, 102, 120, 86, 149]

### exploitation: Step 5: Decrypt and Unmarshal Payload

We find the encrypted blob in the trampoline disassembly: We XOR it with the derived key and decode the result: Now we finally reveal the logic of the hidden payload.

```python
enc = [171, 201, 49, 173, 77, 143, 42, 194, 45, 213, 147, 223, 68, 46, 144, 65, 251, 2, ... , 82, 102]
```

**Expected:** reveal the logic of the hidden payload.

### exploitation: Step 5: Decrypt and Unmarshal Payload (command 2)

We find the encrypted blob in the trampoline disassembly: We XOR it with the derived key and decode the result: Now we finally reveal the logic of the hidden payload.

```python
payload_code = bytes(c ^ key[i % 32] for i, c in enumerate(enc))
payload_func = marshal.loads(payload_code)
dis.dis(payload_func)
```

**Expected:** reveal the logic of the hidden payload.

### exploitation: Step 5: Decrypt and Unmarshal Payload (command 3)

We find the encrypted blob in the trampoline disassembly: We XOR it with the derived key and decode the result: Now we finally reveal the logic of the hidden payload.

Documented artifact:
0           0 RESUME                   0

  2           2 LOAD_CONST               0 (0)
              4 LOAD_CONST               1 (None)
              6 IMPORT_NAME              0 (tensorflow)
              8 STORE_NAME               1 (tf)
             10 LOAD_CONST               0 (0)
             12 LOAD_CONST               1 (None)
             14 IMPORT_NAME              2 (base64)
             16 STORE_NAME               2 (base64)

  4          18 LOAD_CONST               2 (", line 4>)
             20 MAKE_FUNCTION            0
             22 STORE_NAME               3 (payload)
             24 LOAD_CONST               1 (None)
             26 RETURN_VALUE

Disassembly of ", line 4>:
              0 MAKE_CELL               13 (key)

  4           2 RESUME                   0

  5           4 LOAD_GLOBAL              0 (tf)
             16 LOAD_ATTR                1 (keras)
             26 LOAD_ATTR                2 (backend)
             36 LOAD_METHOD              3 (get_value)

  6          58 LOAD_CONST               1 ( at 0x7f42fd54bd70, file

**Expected:** reveal the logic of the hidden payload.

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `ml/Neural-Detonator/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/ml/Neural-Detonator/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
