# CTF AI/ML - Model Attacks - Neural Network Encoder Collision (RootAccess2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67ECA1F54E23581F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-ai-ml/model-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/model-attacks.md#neural-network-encoder-collision-rootaccess2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Given a neural network encoder, find two distinct inputs that produce identical (or nearly identical) output embeddings. This exploits the dimensionality reduction inherent in encoders — the mapping from high-dimensional input to lower-dimensional embedding space is not injective.

## Concept

Apply the documented Neural Network Encoder Collision (RootAccess2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Neural Network Encoder Collision (RootAccess2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Given a neural network encoder, find two distinct inputs that produce identical (or nearly identical) output embeddings. This exploits the dimensionality reduction inherent in enco
- Neural Network Encoder Collision (RootAccess2026)

## Tools

python

## Phases

### analysis: Recognize Neural Network Encoder Collision (RootAccess2026)

Given a neural network encoder, find two distinct inputs that produce identical (or nearly identical) output embeddings. This exploits the dimensionality reduction inherent in encoders — the mapping from high-dimensional input to lower-dimensional embedding space is not injective.

### exploitation: Neural Network Encoder Collision (RootAccess2026)

Apply the documented neural network encoder collision (rootaccess2026) technique with challenge-specific parameters and inspect the result.

```python
import torch
import torch.nn as nn
import torch.optim as optim

# Load the encoder model (weights_only=False required on PyTorch 2.6+ for pickled models)
encoder = torch.load("encoder.pt", map_location="cpu", weights_only=False)
encoder.eval()

# Initialize two random inputs
input_a = torch.randn(1, 3, 64, 64, requires_grad=True)
input_b = torch.randn(1, 3, 64, 64, requires_grad=True)

optimizer = optim.Adam([input_a, input_b], lr=0.005)

for step in range(5000):
    optimizer.zero_grad()

    emb_a = encoder(input_a)
    emb_b = encoder(input_b)

    # Minimize distance between embeddings
    collision_loss = nn.MSELoss()(emb_a, emb_b)

    # Maximize distance between inputs (so they are distinct)
    input_diff = nn.MSELoss()(input_a, input_b)
    diversity_loss = -input_diff  # negative because we want to maximize

    # Regularize to valid range
    range_penalty = (
        torch.relu(-input_a).sum() + torch.relu(input_a - 1).sum() +
        torch.relu(-input_b).sum() + torch.relu(input_b - 1).sum()
    )

    loss = collision_loss + 0.1 * diversity_loss + 0.01 * range_penalty
    loss.backward()
    optimizer.step()

    with torch.no_grad():
        input_a.clamp_(0, 1)
        input_b.clamp_(0, 1)

    if step % 500 == 0:
        dist = (emb_a - emb_b).norm().item()
        inp_dist = (input_a - input_b).norm().item()
        print(f"Step {step}: emb_dist={dist:.8f}, input_dist={inp_dist:.4f}")

# Verify collision
with torch.no_grad():
    final_a = encoder(input_a)
    final_b = encoder(input_b)
    print(f"Final embedding distance: {(final_a - final_b).norm().item():.10f}")
    print(f"Final input distance: {(input_a - input_b).norm().item():.4f}")
    print(f"Embeddings equal: {torch.allclose(final_a, final_b, atol=1e-6)}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-ai-ml/model-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/model-attacks.md#neural-network-encoder-collision-rootaccess2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
