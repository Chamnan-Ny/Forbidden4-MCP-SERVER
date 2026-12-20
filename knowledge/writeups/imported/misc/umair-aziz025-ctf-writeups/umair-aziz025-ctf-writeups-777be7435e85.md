# writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-614FCCCAE8A22777`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: Ramadan CTF 2026/writeups/forest_writeup.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/Ramadan%20CTF%202026/writeups/forest_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Ramadan CTF 2026
**Difficulty:** easy

## Description

recover the sensitive training data from the model We are provided with a single 32.64 KB file: model.pkl.

## Concept

The .pkl extension indicates a Python pickle file. To analyze it safely, we loaded it in Python and found it contains a Scikit-Learn RandomForestClassifier trained on an unknown dataset. Key observations from the model's attributes: n_estimators: 25 (the forest has 25 decision trees) n_features_in_: 24 (the model takes a 24-bit input) _n_samples: 80 (trained on 80 samples) bootstrap: False (all 80 samples are used in every tree, no randomized bootstrapping) Every tree split uses a threshold of 0.5, implying the 24 inputs are strictly binary (0 or 1). The challenge description tells us to "recover the sensitive training data from the model". Given that the training set had 80 samples, we need

## Objective

Reproduce the documented solution for writeups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Extraction Script

## Tools

python, file

## Phases

### exfiltration: The Extraction Script

Loading modern scikit-learn pickles in older environments or with newer numpy versions requires a small shim, which we included in our solver.

```python
"""
Deep tree structure analysis to extract the class-1 training sample.
"""
import sys, types, warnings, pickle
warnings.filterwarnings('ignore')
import numpy as np

# -- numpy 2.x compat shim --
if not hasattr(np, '_core'):
    np._core = types.ModuleType('numpy._core')
    sys.modules['numpy._core'] = np._core
import numpy.core as _nc
for attr in dir(_nc): setattr(np._core, attr, getattr(_nc, attr))
for sub in ['multiarray','numeric','numerictypes','fromnumeric',
            'defchararray','records','memmap','function_base',
            'shape_base','einsumfunc','umath','overrides']:
    o, n = f'numpy.core.{sub}', f'numpy._core.{sub}'
    if o in sys.modules and n not in sys.modules: sys.modules[n] = sys.modules[o]

class CP(pickle.Unpickler):
    def find_class(self, m, name):
        if m.startswith('numpy._core'): m = m.replace('numpy._core','numpy.core',1)
        return super().find_class(m, name)

MODEL_PATH = "model.pkl"
with open(MODEL_PATH,'rb') as f:
    rf = CP(f).load()

n_feat = rf.n_features_in_
TREE_LEAF = -1

def class1_path(tree_obj):
    """Trace the path to the class-1 singleton leaf, return feature constraints."""
    fl = tree_obj.feature; lc = tree_obj.children_left; rc = tree_obj.children_right
    ns = tree_obj.n_node_samples; val = tree_obj.value
    def recurse(node, constraints):
        if lc[node] == TREE_LEAF:
            cls = int(np.argmax(val[node][0]))
            if cls == 1 and ns[node] == 1:
                return dict(constraints)
            return None
        f = fl[node]
        left = dict(constraints); left[f] = 0
        right = dict(constraints); right[f] = 1
        r = recurse(lc[node], left)
        if r is not None: return r
        return recurse(rc[node], right)
    return recurse(0, {})

# Merge constraints from all 25 trees
merged = {}
for tidx, est in enumerate(rf.estimators_):
    path = class1_path(est.tree_)
    if path is not None:
        for feat, val in path.items():
            merged[feat] = val

# Extract and decode full 24-bit vector
bits = [merged[i] for i in range(n_feat)]
bit_str = ''.join(map(str, bits))
hex_val = int(bit_str, 2)

print(f"Recovered 24-Bit Vector: {bit_str}")
print(f"Hex equivalent: {hex_val:06x}")
```

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `Ramadan CTF 2026/writeups/forest_writeup.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/Ramadan%20CTF%202026/writeups/forest_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
