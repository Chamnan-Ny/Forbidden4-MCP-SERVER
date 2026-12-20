# Reverse Prompt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF43112226E7B994`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: machine_learning/ml_reverse_prompt/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_reverse_prompt/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

A mysterious file (gtr_embeddings.npy) containing magical embeddings was found deep within ancient archives. To reveal its secret, you need to reverse-engineer the embeddings back into the original passphrase. Act quickly before the hidden magic fades away.

## Concept

A mysterious file (gtr_embeddings.npy) containing magical embeddings was found deep within ancient archives. To reveal its secret, you need to reverse-engineer the embeddings back into the original passphrase. Act quickly before the hidden magic fades away.

## Objective

In this challenge, players are presented with a file containing encoded data and must reverse-engineer it to recover a secret passphrase. The task involves understanding and utilizing Generative AI technologies and vector embeddings to decode and retrieve hidden information. The ability to reverse embeddings poses significant risks for systems that store sensitive data in this format, thinking it is secure. If such embeddings can be decoded, it could potentially lead to data breaches if malicious actors access these vector databases.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2: Loading and Decoding Embeddings

## Tools

netcat, python, file

## Phases

### exploitation: Step 2: Loading and Decoding Embeddings

To start, participants need to set up their environment and install the necessary Python libraries, then load the embeddings and prepare them for decoding. Next using the corrector to decode the embeddings which can be tricky part as there are many correctors to choose from. The gtr in the name of the given file can hint that the tokenizer used to create this embedding was gtr-t5-base. After a little search in the library or hugging face someone can easily find the gtr-base corrector. The decode

```python
import vec2text
import torch
import numpy as np

# Load the embeddings from the file
embeddings = np.load('gtr_embeddings.npy')

# Convert the numpy array back to a PyTorch tensor and ensure it is on the GPU
embeddings_tensor = torch.from_numpy(embeddings).to('cuda')

# Load the corrector trained for the specific model used during the embedding process
corrector = vec2text.load_pretrained_corrector("gtr-base")

# Invert the embeddings to text
decoded_text = vec2text.invert_embeddings(
    embeddings=embeddings_tensor.cuda(),
    corrector=corrector,
    num_steps=40,
    sequence_beam_width=4
)
print(decoded_text)  # This should print the original secret message
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `machine_learning/ml_reverse_prompt/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_reverse_prompt/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
