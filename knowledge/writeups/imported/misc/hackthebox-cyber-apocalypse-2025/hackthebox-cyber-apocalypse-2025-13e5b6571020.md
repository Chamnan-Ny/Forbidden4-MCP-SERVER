# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F5A7D5C35B1C09E1`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: machine_learning/ml_reverse_prompt/htb/solver.ipynb
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_reverse_prompt/htb/solver.ipynb
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Public cyber apocalypse 2025 write-up for solver.

## Concept

Public cyber apocalypse 2025 write-up for solver.

## Objective

Reproduce the documented solution for solver and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
!pip install -q vec2text
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import vec2text
import torch
import numpy as np
#from transformers import AutoModel, AutoTokenizer, PreTrainedTokenizer, PreTrainedModel

# Load the embeddings from the file
embeddings = np.load('embeddings.npy')

# embeddings back in PyTorch and on a GPU:
embeddings_tensor = torch.from_numpy(embeddings).to('cuda')
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
corrector = vec2text.load_pretrained_corrector("gtr-base")

vec2text.invert_embeddings(
    embeddings=embeddings_tensor.cuda(),
    corrector=corrector,
    num_steps=40,
    sequence_beam_width=4
)
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `machine_learning/ml_reverse_prompt/htb/solver.ipynb`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_reverse_prompt/htb/solver.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
