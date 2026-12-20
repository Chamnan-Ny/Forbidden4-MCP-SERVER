---
id: challenge-ml-model-analysis-e9bc60
name: ml model analysis
description: If we don’t have torchinfo, we need to install it at first. Here is the code for investigation.
category: pwn
triggers: [ml model analysis, general, unknown, model, analysis]
tools: [python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-9d20b0f72480
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# ml model analysis

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-9d20b0f72480.json` (`TECH-9AFDB3819656E027`)
**Source validation:** `imported`

## When to use

- ml model analysis
- general
- Unknown

## Steps

### 1. Using PyTorch

If we don’t have torchinfo, we need to install it at first. Here is the code for investigation.

```bash
pip install torchinfo
```

### 2. Using PyTorch (command 2)

If we don’t have torchinfo, we need to install it at first. Here is the code for investigation.

```python
import torch
from torchinfo import summary

model = torch.load("example.pt")
model.eval() # it's not required for investigation only but required when inferening

batch_size = 16
print(summary(model=model, input_size=(batch_size, 3, 16, 16)))

# Also simply show model's state dict
print(model.state_dict)
```

### 3. ModelScan

ModelScan is a machine learning model scanner to protect againt Model Serialization Attacks.

```bash
# -p: Path to the file
modelscan -p example.h5
modelscan -p example.pt

# Scan all models in Hugging Face Repository
modelscan -hf owner/model-repository-name
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
