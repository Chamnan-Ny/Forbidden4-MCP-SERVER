---
id: ctf-ai-ml-adversarial-ml-backdoor-detection-in-neural-networks-foundational
name: CTF AI/ML - Adversarial ML - Backdoor Detection in Neural Networks (Foundational)
description: Given a suspicious model, determine whether it contains a backdoor and identify the trigger pattern. Detection relies on the fact that backdoored models have abnormal neuron activation patterns when processing triggered inputs.
category: misc
triggers: [backdoor detection in neural networks foundational, general, miscellaneous, ctf, adversarial, backdoor, detection, neural, networks, foundational]
tools: [python, numpy]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-ctf-ai-ml-adversarial-ml-backdoor-detection-in-neural-netwo
source_type: technique
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF AI/ML - Adversarial ML - Backdoor Detection in Neural Networks (Foundational)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-ai-ml-adversarial-ml-backdoor-detection-in-neural-networks-foundational-d2d9df9.json` (`TECH-C44B38572A1AACF1`)
**Source validation:** `imported`

## When to use

- Backdoor Detection in Neural Networks (Foundational)
- general
- miscellaneous

## Steps

### 1. Recognize Backdoor Detection in Neural Networks (Foundational)

Given a suspicious model, determine whether it contains a backdoor and identify the trigger pattern. Detection relies on the fact that backdoored models have abnormal neuron activation patterns when processing triggered inputs.

### 2. Backdoor Detection in Neural Networks (Foundational)

Apply the documented backdoor detection in neural networks (foundational) technique with challenge-specific parameters and inspect the result.

```python
import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np

def neural_cleanse(model, num_classes, input_shape, device="cpu"):
    """
    Neural Cleanse (Wang et al., 2019): Reverse-engineer potential triggers.
    For each class, find the smallest trigger that causes all inputs to
    be classified as that class. Anomalously small triggers indicate backdoor.
    """
    model.eval()
    results = {}

    for target_class in range(num_classes):
        # Optimize a mask and pattern (trigger)
        mask = torch.zeros(1, 1, *input_shape[1:], device=device, requires_grad=True)
        pattern = torch.zeros(1, *input_shape, device=device, requires_grad=True)
        optimizer = optim.Adam([mask, pattern], lr=0.1)

        for step in range(500):
            optimizer.zero_grad()

            # Apply trigger: x_triggered = (1-mask)*x + mask*pattern
            # Use a batch of random clean inputs
            x_clean = torch.rand(16, *input_shape, device=device)
            m = torch.sigmoid(mask)
            x_triggered = (1 - m) * x_clean + m * torch.sigmoid(pattern)

            output = model(x_triggered)
            # Maximize probability of target class
            class_loss = nn.CrossEntropyLoss()(output, torch.full((16,), target_class, device=device))
            # Minimize trigger size (L1 norm of mask)
            reg_loss = torch.sigmoid(mask).sum()

            loss = class_loss + 0.01 * reg_loss
            loss.backward()
            optimizer.step()

        final_mask = torch.sigmoid(mask).detach()
        trigger_size = final_mask.sum().item()
        results[target_class] = {
            "trigger_size": trigger_size,
            "mask": final_mask,
            "pattern": torch.sigmoid(pattern).detach(),
        }
        print(f"Class {target_class}: trigger L1 norm = {trigger_size:.2f}")

    # Detect anomaly: backdoor class has significantly smaller trigger
    sizes = [r["trigger_size"] for r in results.values()]
    median_size = np.median(sizes)
    mad = np.median([abs(s - median_size) for s in sizes])

    for cls, r in results.items():
        anomaly_score = abs(r["trigger_size"] - median_size) / (mad + 1e-10)
        if anomaly_score > 2.0 and r["trigger_size"] < median_size:
            print(f"\n*** BACKDOOR DETECTED: class {cls} (anomaly score: {anomaly_score:.2f})")
            print(f"    Trigger size: {r['trigger_size']:.2f} vs median: {median_size:.2f}")
            return cls, r

    print("\nNo backdoor detected.")
    return None, None

# Alternative: Activation Clustering
def activation_clustering(model, data_loader, layer_name, num_classes):
    """
    Detect backdoor by clustering penultimate layer activations.
    Backdoored samples form a separate cluster from clean samples.
    """
    from sklearn.cluster import KMeans
    from sklearn.decomposition import PCA

    activations = {c: [] for c in range(num_classes)}
    hooks = []

    def get_activation(name):
        def hook(model, input, output):
            activations["current"] = output.detach().cpu().numpy()
        return hook

    # Register hook on penultimate layer
    for name, module in model.named_modules():
        if name == layer_name:
            hooks.append(module.register_forward_hook(get_activation(name)))

    # Collect activations
    model.eval()
    class_activations = {c: [] for c in range(num_classes)}
    with torch.no_grad():
        for x, y in data_loader:
            model(x)
            act = activations["current"].reshape(x.shape[0], -1)
            for i, label in enumerate(y):
                class_activations[label.item()].append(act[i])

    for h in hooks:
        h.remove()

    # For each class, cluster activations and check for separation
    for cls in range(num_classes):
        acts = np.array(class_activations[cls])
        if len(acts) < 10:
            continue

        # Reduce dimensions and cluster
        pca = PCA(n_components=10)
        reduced = pca.fit_transform(acts)
        kmeans = KMeans(n_clusters=2, random_state=0).fit(reduced)

        # If one cluster is much smaller, it might be the poisoned subset
        counts = np.bincount(kmeans.labels_)
        ratio = min(counts) / max(counts)
        if ratio < 0.35:  # 35% threshold
            print(f"Class {cls}: suspicious cluster split ({counts[0]} vs {counts[1]})")

# Usage
backdoor_class, trigger_info = neural_cleanse(
    model, num_classes=10, input_shape=(3, 32, 32)
)
```

## Placeholders to review

`BACKDOOR`, `DETECTED`, `PCA`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
