# Runebound Secret

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3EB93FCFD636C778`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: machine_learning/ml_enchanted_weights/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_enchanted_weights/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

In the depths of Eldoria's Crystal Archives, you've discovered a mystical artifact—an enchanted neural crystal named eldorian_artifact.pth. Legends speak of a hidden incantation—an ancient secret flag—imbued directly within its crystalline structure.

## Concept

In the depths of Eldoria's Crystal Archives, you've discovered a mystical artifact—an enchanted neural crystal named eldorian_artifact.pth. Legends speak of a hidden incantation—an ancient secret flag—imbued directly within its crystalline structure.

## Objective

Participants must inspect the given neural model artifact (eldorian_artifact.pth) to uncover and decode a hidden message embedded within its weights. The task is to load and analyze the model to retrieve the secret incantation (flag).

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Loading the Artifact
- Step 2: Inspecting and Decoding the Weights

## Tools

file

## Phases

### analysis: Step 1: Loading the Artifact

First, you need to load the model artifact using PyTorch to inspect its structure and weights.

```text
import torch

model = SecretModel()
model.load_state_dict(torch.load("eldorian_artifact.pth"))
```

### exploitation: Step 2: Inspecting and Decoding the Weights

After loading, you should inspect the weights of the model's hidden layer to decode the secret ASCII-encoded message. The decoded output reveals the flag: Flag: <REDACTED_FLAG>

Documented artifact:
# Extract the diagonal weights
weights = model.hidden.weight.detach().numpy()
print(weights)
ascii_values = weights.diagonal().astype(int)

# Decode ASCII to characters
flag = ''.join(chr(x) for x in ascii_values)
print("Flag:", flag)

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `machine_learning/ml_enchanted_weights/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_enchanted_weights/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
