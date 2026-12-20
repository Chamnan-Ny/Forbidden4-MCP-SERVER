# CTF AI/ML - Model Attacks - ML Model Inversion via Gradient Descent (BSidesSF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3E55BD2193458CB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-ai-ml/model-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/model-attacks.md#ml-model-inversion-via-gradient-descent-bsidessf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Given a trained model and a target output (e.g., a specific class label or embedding vector), recover the input by optimizing a random input tensor using gradient descent to minimize the distance between the model's output and the target.

## Concept

Apply the documented ML Model Inversion via Gradient Descent (BSidesSF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented ML Model Inversion via Gradient Descent (BSidesSF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Given a trained model and a target output (e.g., a specific class label or embedding vector), recover the input by optimizing a random input tensor using gradient descent to minimi
- ML Model Inversion via Gradient Descent (BSidesSF 2025)

## Tools

python

## Phases

### analysis: Recognize ML Model Inversion via Gradient Descent (BSidesSF 2025)

Given a trained model and a target output (e.g., a specific class label or embedding vector), recover the input by optimizing a random input tensor using gradient descent to minimize the distance between the model's output and the target.

### exploitation: ML Model Inversion via Gradient Descent (BSidesSF 2025)

Apply the documented ml model inversion via gradient descent (bsidessf 2025) technique with challenge-specific parameters and inspect the result.

```python
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import transforms
from PIL import Image

# Load the challenge model
# NOTE (PyTorch 2.6+): torch.load defaults to weights_only=True, which blocks
# full pickled models. CTF model files need weights_only=False (only load
# files you trust — untrusted pickles can execute arbitrary code).
model = torch.load("challenge_model.pt", map_location="cpu", weights_only=False)
model.eval()

# Target: the output we want to invert (e.g., a specific embedding or class)
target_output = torch.load("target_embedding.pt", weights_only=False)  # shape depends on model

# Initialize random input (e.g., 3x224x224 image)
input_tensor = torch.randn(1, 3, 224, 224, requires_grad=True)

optimizer = optim.Adam([input_tensor], lr=0.01)
mse_loss = nn.MSELoss()

for step in range(2000):
    optimizer.zero_grad()
    output = model(input_tensor)
    loss = mse_loss(output, target_output)

    # Optional: add total variation regularization for smoother images
    tv_loss = (
        torch.sum(torch.abs(input_tensor[:, :, :, :-1] - input_tensor[:, :, :, 1:])) +
        torch.sum(torch.abs(input_tensor[:, :, :-1, :] - input_tensor[:, :, 1:, :]))
    )
    total_loss = loss + 1e-4 * tv_loss

    total_loss.backward()
    optimizer.step()

    # Clamp to valid image range
    with torch.no_grad():
        input_tensor.clamp_(0, 1)

    if step % 200 == 0:
        print(f"Step {step}: loss={loss.item():.6f}")

# Save recovered image
recovered = input_tensor.squeeze(0).detach()
img = transforms.ToPILImage()(recovered)
img.save("recovered_input.png")
print("Recovered input saved to recovered_input.png")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-ai-ml/model-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/model-attacks.md#ml-model-inversion-via-gradient-descent-bsidessf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
