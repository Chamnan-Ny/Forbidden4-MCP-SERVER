# CTF AI/ML - Model Attacks - Membership Inference Attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A5311F24D1C9B0AA`
> Repository: ljagiello/ctf-skills
> Original path: ctf-ai-ml/model-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/model-attacks.md#membership-inference-attack
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Determine whether a specific data sample was part of the model's training set. Training data members typically produce higher confidence predictions and lower loss values than non-members, because the model has memorized them to some degree.

## Concept

Apply the documented Membership Inference Attack technique when a challenge shows the same pattern.

## Objective

Apply the documented Membership Inference Attack technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Determine whether a specific data sample was part of the model's training set. Training data members typically produce higher confidence predictions and lower loss values than non-
- Membership Inference Attack

## Tools

python, numpy

## Phases

### analysis: Recognize Membership Inference Attack

Determine whether a specific data sample was part of the model's training set. Training data members typically produce higher confidence predictions and lower loss values than non-members, because the model has memorized them to some degree.

### exploitation: Membership Inference Attack

Apply the documented membership inference attack technique with challenge-specific parameters and inspect the result.

```python
import torch
import torch.nn.functional as F
import numpy as np
from sklearn.metrics import roc_auc_score

# Load challenge model (weights_only=False required on PyTorch 2.6+ for pickled models)
model = torch.load("target_model.pt", map_location="cpu", weights_only=False)
model.eval()

def get_prediction_metrics(model, x, true_label):
    """Compute metrics that distinguish members from non-members."""
    with torch.no_grad():
        logits = model(x.unsqueeze(0))
        probs = F.softmax(logits, dim=1)
        confidence = probs[0, true_label].item()
        loss = F.cross_entropy(logits, torch.tensor([true_label])).item()
        entropy = -(probs * torch.log(probs + 1e-10)).sum().item()
    return {
        "confidence": confidence,
        "loss": loss,
        "entropy": entropy,
        "top1_margin": (probs.max() - probs.topk(2).values[0, 1]).item(),
    }

# Method 1: Simple threshold attack
# Members typically have higher confidence and lower loss
def threshold_attack(metrics, threshold=0.9):
    """Predict membership based on confidence threshold."""
    return metrics["confidence"] > threshold

# Method 2: Shadow model attack (more sophisticated)
# Train shadow models on known in/out splits to learn the membership signal
def shadow_model_attack(target_model, candidate_samples, candidate_labels):
    """Use multiple metrics to predict membership."""
    results = []
    for x, y in zip(candidate_samples, candidate_labels):
        m = get_prediction_metrics(target_model, x, y)
        # High confidence + low loss + low entropy = likely member
        score = m["confidence"] - 0.5 * m["entropy"]
        results.append({
            "sample_label": y,
            "member_score": score,
            **m,
        })

    # Sort by membership likelihood
    results.sort(key=lambda r: r["member_score"], reverse=True)
    return results

# Example usage
candidate = torch.randn(3, 224, 224)  # single candidate image
label = 5  # true class
metrics = get_prediction_metrics(model, candidate, label)
print(f"Confidence: {metrics['confidence']:.4f}")
print(f"Loss: {metrics['loss']:.4f}")
print(f"Entropy: {metrics['entropy']:.4f}")
print(f"Likely member: {threshold_attack(metrics)}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-ai-ml/model-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/model-attacks.md#membership-inference-attack

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
