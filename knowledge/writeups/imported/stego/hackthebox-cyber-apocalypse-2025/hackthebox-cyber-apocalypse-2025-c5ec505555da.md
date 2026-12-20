# Crystal Corruption

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D1CBAF0224C4E2DC`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: machine_learning/ml_crystal_corruption/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_crystal_corruption/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

In this challenge, you are given a seemingly innocent machine learning model file, resnet18.pth. However, loading the model triggers suspicious activities. Your task is to analyze the model, understand the hidden mechanics, and extract the embedded payload to discover the flag.

## Concept

In this challenge, you are given a seemingly innocent machine learning model file, resnet18.pth. However, loading the model triggers suspicious activities. Your task is to analyze the model, understand the hidden mechanics, and extract the embedded payload to discover the flag.

## Objective

In this challenge, you are given a seemingly innocent machine learning model file, resnet18.pth. However, loading the model triggers suspicious activities. Your task is to analyze the model, understand the hidden mechanics, and extract the embedded payload to discover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 3: Decoding the Hidden Message

## Tools

python, strings, file

## Phases

### exploitation: Step 3: Decoding the Hidden Message

Assuming that a steganographic technique was used to embed data into the model's layers, I decided to focus on extracting data from the tensor's least significant bits. Here’s the approach I took: 1. Extract tensor data: Iterate through each parameter tensor in the model. 2. Bit manipulation: For each tensor, convert the tensor data to its binary form and attempt to extract hidden bits. 3. Reassemble and decode: Reconstruct the extracted bits into bytes and attempt to decode them into a readable

```text
import numpy as np

def stego_decode(tensor, n=3):
    # Convert tensor data to numpy array for manipulation
    tensor_np = tensor.numpy()
    bits = np.unpackbits(tensor_np.view(dtype=np.uint8))

    # Extract the least significant bits
    payload_bits = np.concatenate([bits[i::tensor_np.dtype.itemsize * 8] for i in range(8-n, 8)])

    # Reassemble bits into bytes
    payload_bytes = np.packbits(payload_bits).tobytes()

    try:
        # Attempt to decode the bytes into a string
        decoded_message = payload_bytes.decode('utf-8')
        print("Decoded Message:", decoded_message)
    except UnicodeDecodeError:
        print("Failed to decode payload.")

# Applying the decoding function to each tensor in the model
for name, param in model.items():
    print(f"Decoding data from tensor: {name}")
    stego_decode(param)
```

**Expected:** output: Executing the above script revealed some strings that seemed to be the script.

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `machine_learning/ml_crystal_corruption/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_crystal_corruption/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
