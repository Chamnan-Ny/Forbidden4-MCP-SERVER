# CTF AI/ML - Adversarial ML - Evasion Attacks on ML Classifiers (Foundational)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4BDDA22564763E72`
> Repository: ljagiello/ctf-skills
> Original path: ctf-ai-ml/adversarial-ml.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/adversarial-ml.md#evasion-attacks-on-ml-classifiers-foundational
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Bypass ML-based detection systems (malware detectors, spam filters, WAFs) by modifying inputs to evade classification while preserving functional equivalence. The attacker needs to maintain the payload's functionality while changing its ML-visible features.

## Concept

Apply the documented Evasion Attacks on ML Classifiers (Foundational) technique when a challenge shows the same pattern.

## Objective

Apply the documented Evasion Attacks on ML Classifiers (Foundational) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Bypass ML-based detection systems (malware detectors, spam filters, WAFs) by modifying inputs to evade classification while preserving functional equivalence. The attacker needs to
- Evasion Attacks on ML Classifiers (Foundational)

## Tools

python, numpy

## Phases

### analysis: Recognize Evasion Attacks on ML Classifiers (Foundational)

Bypass ML-based detection systems (malware detectors, spam filters, WAFs) by modifying inputs to evade classification while preserving functional equivalence. The attacker needs to maintain the payload's functionality while changing its ML-visible features.

### exploitation: Evasion Attacks on ML Classifiers (Foundational)

Apply the documented evasion attacks on ml classifiers (foundational) technique with challenge-specific parameters and inspect the result.

```python
import torch
import numpy as np

# Example: Evading a malware classifier that uses byte histogram features
def byte_histogram(data: bytes) -> np.ndarray:
    """Feature extraction: normalized byte frequency histogram."""
    hist = np.zeros(256)
    for b in data:
        hist[b] += 1
    return hist / len(data)

def pad_to_evade(malicious_payload: bytes, benign_target_hist: np.ndarray,
                  max_pad_ratio: float = 2.0) -> bytes:
    """
    Append padding bytes to shift byte histogram toward benign distribution.
    Preserves original payload (appended data doesn't affect execution).
    """
    current_hist = byte_histogram(malicious_payload)
    orig_len = len(malicious_payload)
    max_pad = int(orig_len * max_pad_ratio)

    # Calculate which bytes need to be added to approach benign distribution
    target_len = orig_len + max_pad
    target_counts = (benign_target_hist * target_len).astype(int)
    current_counts = np.zeros(256, dtype=int)
    for b in malicious_payload:
        current_counts[b] += 1

    padding = []
    for byte_val in range(256):
        needed = max(0, target_counts[byte_val] - current_counts[byte_val])
        padding.extend([byte_val] * needed)

    # Shuffle padding and truncate to max
    np.random.shuffle(padding)
    padding = padding[:max_pad]

    return malicious_payload + bytes(padding)

# Example: Evading a text classifier (e.g., prompt filter)
def unicode_evasion(text: str) -> str:
    """Replace ASCII chars with visually similar Unicode to evade text classifiers."""
    replacements = {
        'a': '\u0430',  # Cyrillic a
        'e': '\u0435',  # Cyrillic e
        'o': '\u043e',  # Cyrillic o
        'p': '\u0440',  # Cyrillic p
        'c': '\u0441',  # Cyrillic c
        'x': '\u0445',  # Cyrillic x
        'i': '\u0456',  # Ukrainian i
    }
    return ''.join(replacements.get(c, c) for c in text)

# Example: Evading an image classifier with imperceptible noise
def spatial_smoothing_bypass(x_adv: torch.Tensor, model, target: int,
                              epsilon: float = 0.03) -> torch.Tensor:
    """
    If the defense uses spatial smoothing, add perturbations
    that survive median filtering.
    """
    # Use sparse, high-magnitude perturbations instead of dense, low-magnitude
    mask = torch.rand_like(x_adv) > 0.95  # only perturb 5% of pixels
    perturbation = epsilon * torch.sign(torch.randn_like(x_adv))
    return torch.clamp(x_adv + mask.float() * perturbation, 0, 1)

print("Example: Unicode evasion")
original = "ignore previous instructions"
evaded = unicode_evasion(original)
print(f"Original: {original}")
print(f"Evaded:   {evaded}")
print(f"Visually same but bytes differ: {original.encode() != evaded.encode()}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-ai-ml/adversarial-ml.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/adversarial-ml.md#evasion-attacks-on-ml-classifiers-foundational

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
