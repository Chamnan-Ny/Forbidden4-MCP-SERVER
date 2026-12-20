# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B26A13B390F4E5E`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: machine_learning/ml_enchanted_weights/htb/solver.py
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_enchanted_weights/htb/solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Extract the diagonal weights Decode ASCII to characters

## Concept

Extract the diagonal weights Decode ASCII to characters

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous

## Phases

### analysis: Review the documented script

Extract the diagonal weights Decode ASCII to characters

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
import torch

model = SecretModel()
model.load_state_dict(torch.load("eldorian_artifact.pth"))

# Extract the diagonal weights
weights = model.hidden.weight.detach().numpy()
print(weights)
ascii_values = weights.diagonal().astype(int)

# Decode ASCII to characters
flag = ''.join(chr(x) for x in ascii_values)
print("Flag:", flag)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `machine_learning/ml_enchanted_weights/htb/solver.py`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_enchanted_weights/htb/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
