# ML Connoisseur — Write‑up (101 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0DE81BDBAE3526EE`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Reverse/ML Connoisseur/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Reverse/ML%20Connoisseur/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** UofTCTF
**Difficulty:** 

## Description

At first glance, chal.py looks like a normal image classifier: give it an image and it prints a digit 0–9. The trick is that model.py also contains a second, very strange submodule. That submodule contains a method called get_ref() which returns a fixed tensor (the “reference”). The model can compare your input’s internal features against this reference. So the “model behaves oddly” because it is not only classifying digits — it also contains a hidden target representation that we can recover. This is exactly what “model inversion” refers to: if we can compute gradients through the model, we can search for an input image that produces a chosen internal activation.

## Concept

At first glance, chal.py looks like a normal image classifier: give it an image and it prints a digit 0–9. The trick is that model.py also contains a second, very strange submodule. That submodule contains a method called get_ref() which returns a fixed tensor (the “reference”). The model can compare your input’s internal features against this reference. So the “model behaves oddly” because it is not only classifying digits — it also contains a hidden target representation that we can recover. This is exactly what “model inversion” refers to: if we can compute gradients through the model, we can search for an input image that produces a chosen internal activation.

## Objective

Reproduce the documented solution for ML Connoisseur — Write‑up (101 solves) and recover the flag.

## Prerequisites

- If torch is missing, install requirements. On some systems you may need a venv: If your system blocks global pip installs (PEP 668), a workaround is: Install: pip install -r requirements.txt; python3 -m pip install --user --break-system-packages -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Run the challenge and confirm the “digit classifier” behavior
- Step 3 — Find the “entry” model class and the hidden reference
- Step 3 — Find the “entry” model class and the hidden reference (command 2)
- Step 4 — The idea of the solve (model inversion)

## Tools

python, strings

## Phases

### analysis: Step 1 — Run the challenge and confirm the “digit classifier” behavior

Example: You should see 0. Running all 10 examples prints 0..9. So far, it looks like a normal digit classifier.

```bash
python3 chal.py examples/0.png
```

### analysis: Step 3 — Find the “entry” model class and the hidden reference

Open model.py and search for: You’ll find the class: chal.py uses this flag (entry) so it can automatically find “the model class to run” without hardcoding its name. Now the key observation: inside the model there’s a submodule called G0gosqu1d, and its class (g0gO) has a method: That returned tensor is the “target” internal representation the challenge is hiding.

```python
class G0G0sQuid(torch.nn.Module):
    __entry__ = True
```

**Expected:** __entry__ = True

### analysis: Step 3 — Find the “entry” model class and the hidden reference (command 2)

Open model.py and search for: You’ll find the class: chal.py uses this flag (entry) so it can automatically find “the model class to run” without hardcoding its name. Now the key observation: inside the model there’s a submodule called G0gosqu1d, and its class (g0gO) has a method: That returned tensor is the “target” internal representation the challenge is hiding.

```python
def get_ref(self):
    ...
    return
```

**Expected:** __entry__ = True

### exploitation: Step 4 — The idea of the solve (model inversion)

Let: sub = net.G0gosqu1d (the weird feature extractor) ref = sub.get_ref() (the hidden reference activation) We want to find an image x such that: In this challenge, ref is a tensor of shape [1, 192, 32, 32] — you can think of it as “what the model sees” after applying its secret feature extractor. Because sub is implemented using differentiable PyTorch ops, we can: 1. Start from a random/blank image 2. Compute the loss MSE(sub(x), ref) 3. Backpropagate gradients to pixels 4. Update pixels with

```python
x = sigmoid(z)   # ensures x is in (0, 1)
```

**Expected:** sub(x) ≈ ref

### exploitation: Step 5 — Solve script

This folder includes a ready‑to‑run solve.py that performs the model inversion. If you want to understand it, here is the full script: Run it: You’ll get recovered.png, which contains the flag text.

```python
import torch
import torch.nn.functional as F
from PIL import Image
import numpy as np
import model

def find_entry_class(module):
    for obj in module.__dict__.values():
        if isinstance(obj, type) and getattr(obj, "__entry__", False):
            return obj
    raise RuntimeError("Could not find __entry__ model class")

def main():
    Entry = find_entry_class(model)
    net = Entry()
    net.load_state_dict(torch.load("weights.pt", map_location="cpu"))
    net.eval()

    sub = net.G0gosqu1d
    ref = sub.get_ref().detach()

    # Optimize z, map to pixels with sigmoid so pixels stay in [0,1]
    z = torch.zeros(1, 3, 256, 256, requires_grad=True)
    opt = torch.optim.Adam([z], lr=0.5)

    steps = 30  # increase for a cleaner image (e.g. 100+), but it will be slower
    for i in range(1, steps + 1):
        opt.zero_grad(set_to_none=True)
        x = torch.sigmoid(z)
        y = sub(x)
        loss = F.mse_loss(y, ref)
        loss.backward()
        opt.step()
        if i <= 3 or i % 5 == 0:
            print(f"step {i:3d} | loss={loss.item():.6f}")

    x = torch.sigmoid(z).detach().squeeze(0).permute(1, 2, 0).cpu().numpy()
    img = (x * 255).round().clip(0, 255).astype(np.uint8)
    Image.fromarray(img, mode="RGB").save("recovered.png")
    print("wrote recovered.png")

if __name__ == "__main__":
    main()
```

### exploitation: Step 5 — Solve script (command 2)

This folder includes a ready‑to‑run solve.py that performs the model inversion. If you want to understand it, here is the full script: Run it: You’ll get recovered.png, which contains the flag text.

```bash
python3 solve.py
```

### analysis: Installing dependencies

If torch is missing, install requirements. On some systems you may need a venv: If your system blocks global pip installs (PEP 668), a workaround is:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### analysis: Installing dependencies (command 2)

If torch is missing, install requirements. On some systems you may need a venv: If your system blocks global pip installs (PEP 668), a workaround is:

```bash
python3 -m pip install --user --break-system-packages -r requirements.txt
```

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Reverse/ML Connoisseur/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Reverse/ML%20Connoisseur/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
