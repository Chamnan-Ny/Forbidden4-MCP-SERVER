# CTF AI/ML - Adversarial ML - Data Poisoning (Foundational)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E7C7D942DE363602`
> Repository: ljagiello/ctf-skills
> Original path: ctf-ai-ml/adversarial-ml.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/adversarial-ml.md#data-poisoning-foundational
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Inject specially crafted training samples that cause the model to learn attacker-controlled behavior. In CTF challenges, you may be given a training pipeline and asked to submit poisoned data that creates a backdoor — any input with a specific trigger pattern gets classified as the attacker's chosen class.

## Concept

Apply the documented Data Poisoning (Foundational) technique when a challenge shows the same pattern.

## Objective

Apply the documented Data Poisoning (Foundational) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Inject specially crafted training samples that cause the model to learn attacker-controlled behavior. In CTF challenges, you may be given a training pipeline and asked to submit po
- Data Poisoning (Foundational)

## Tools

python, numpy

## Phases

### analysis: Recognize Data Poisoning (Foundational)

Inject specially crafted training samples that cause the model to learn attacker-controlled behavior. In CTF challenges, you may be given a training pipeline and asked to submit poisoned data that creates a backdoor — any input with a specific trigger pattern gets classified as the attacker's chosen class.

### exploitation: Data Poisoning (Foundational)

Apply the documented data poisoning (foundational) technique with challenge-specific parameters and inspect the result.

```python
import torch
import numpy as np
from PIL import Image
from torchvision import transforms

def create_backdoor_trigger(image: torch.Tensor, trigger_pattern: str = "pixel",
                             target_class: int = 0) -> tuple:
    """
    Add a backdoor trigger to an image.
    Returns (poisoned_image, target_label).
    """
    poisoned = image.clone()

    if trigger_pattern == "pixel":
        # Small pixel patch in corner (BadNets style)
        poisoned[:, 0:3, 0:3] = 1.0  # white 3x3 patch in top-left
    elif trigger_pattern == "blend":
        # Blend with a trigger image (invisible to humans)
        trigger = torch.rand_like(image)  # random pattern
        alpha = 0.1  # low opacity = hard to detect
        poisoned = (1 - alpha) * image + alpha * trigger
    elif trigger_pattern == "warping":
        # Subtle image warping (WaNet style)
        # Apply small elastic deformation
        grid = torch.stack(torch.meshgrid(
            torch.linspace(-1, 1, image.shape[1]),
            torch.linspace(-1, 1, image.shape[2]),
            indexing="ij"
        ), dim=-1).unsqueeze(0)
        # Add sinusoidal warping
        grid[:, :, :, 0] += 0.03 * torch.sin(5 * grid[:, :, :, 1])
        grid[:, :, :, 1] += 0.03 * torch.sin(5 * grid[:, :, :, 0])
        poisoned = torch.nn.functional.grid_sample(
            image.unsqueeze(0), grid, align_corners=True
        ).squeeze(0)

    return poisoned, target_class

def poison_training_set(clean_images, clean_labels, poison_rate=0.05,
                         target_class=0, trigger="pixel"):
    """
    Poison a fraction of training data with backdoor triggers.
    All poisoned samples get relabeled to target_class.
    """
    n_poison = int(len(clean_images) * poison_rate)
    indices = np.random.choice(len(clean_images), n_poison, replace=False)

    poisoned_images = clean_images.clone()
    poisoned_labels = clean_labels.clone()

    for idx in indices:
        poisoned_images[idx], poisoned_labels[idx] = create_backdoor_trigger(
            clean_images[idx], trigger_pattern=trigger, target_class=target_class
        )

    print(f"Poisoned {n_poison}/{len(clean_images)} samples ({poison_rate*100:.1f}%)")
    print(f"All poisoned samples labeled as class {target_class}")
    return poisoned_images, poisoned_labels

# Verification: check that backdoor works on a trained model
def verify_backdoor(model, clean_image, trigger="pixel", target_class=0):
    """Check that trigger activates backdoor."""
    model.eval()
    with torch.no_grad():
        clean_pred = model(clean_image.unsqueeze(0)).argmax(dim=1).item()
        poisoned, _ = create_backdoor_trigger(clean_image, trigger, target_class)
        poison_pred = model(poisoned.unsqueeze(0)).argmax(dim=1).item()
    print(f"Clean prediction: {clean_pred}")
    print(f"Poisoned prediction: {poison_pred} (target: {target_class})")
    print(f"Backdoor active: {poison_pred == target_class}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-ai-ml/adversarial-ml.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/adversarial-ml.md#data-poisoning-foundational

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
