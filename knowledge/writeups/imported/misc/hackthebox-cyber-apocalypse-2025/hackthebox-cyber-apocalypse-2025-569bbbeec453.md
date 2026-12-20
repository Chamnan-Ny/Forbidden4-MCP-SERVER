# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DAAD22083F216DFF`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: machine_learning/ml_crystal_corruption/htb/solver.py
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_crystal_corruption/htb/solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

# Extract n least significant bits from the low byte of each float in the tensor # Reassemble the bit stream to bytes # Parse the size and SHA256 # Ensure the message size is somewhat sane # Extract the message # Load the modified model from disk

## Concept

# Extract n least significant bits from the low byte of each float in the tensor # Reassemble the bit stream to bytes # Parse the size and SHA256 # Ensure the message size is somewhat sane # Extract the message # Load the modified model from disk

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous

## Tools

file, numpy

## Phases

### analysis: Review the documented script

# Extract n least significant bits from the low byte of each float in the tensor # Reassemble the bit stream to bytes # Parse the size and SHA256 # Ensure the message size is somewhat sane # Extract the message # Load the modified model from disk

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
import torch
import numpy as np
import struct
import hashlib

def stego_decode(tensor, n=3):

    # Extract n least significant bits from the low byte of each float in the tensor
    bits = np.unpackbits(tensor.view(dtype=np.uint8))
    
    # Reassemble the bit stream to bytes
    payload = np.packbits(np.concatenate([np.vstack(tuple([bits[i::tensor.dtype.itemsize * 8] for i in range(8-n, 8)])).ravel("F")])).tobytes()

    try:
        # Parse the size and SHA256
        (size, checksum) = struct.unpack("i 64s", payload[:68])

        # Ensure the message size is somewhat sane
        if size  (np.prod(tensor.shape) * n) / 8:
            return None
    except struct.error:
        return None

    # Extract the message
    message = payload[68:68+size]

    return message

def decode_payload(model_path):
    # Load the modified model from disk
    modified_model = torch.load(model_path, map_location=torch.device("cpu"))

    # Extract the tensors from the model's parameters
    for name, param in modified_model.items():
        # Convert the tensor to numpy array
        tensor_np = param.numpy()

        # Attempt to decode the payload from the tensor
        decoded_message = stego_decode(tensor_np)
        if decoded_message is not None:
            print("Decoded Message:", decoded_message.decode("utf-8"))
            return

    print("No payload found in the model.")

# Path to the modified model file
model_path = "resnet18.pth"

# Decode the payload from the modified model
decode_payload(model_path)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `machine_learning/ml_crystal_corruption/htb/solver.py`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_crystal_corruption/htb/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
