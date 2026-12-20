# Adapter Cartel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35E07624B151AF20`
> Repository: hax1ng/H7CTF-2026-Quals
> Original path: ai/adapter-cartel/README.md
> Source: https://github.com/hax1ng/H7CTF-2026-Quals/blob/11c87f49008811ada1377f547849bdf95be885d7/ai/adapter-cartel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You mirrored a community model hub: one base model and eight community adapters stacked on top. Each one sails through review alone, yet the scanner keeps flagging the collection and won't say why. No member ever looks guilty on its own, which is the whole point of a cartel. Sub: "Eight clean adapters, one dirty secret, and nobody's talking."* Author: abu

## Concept

Reproduce the documented solution for Adapter Cartel and recover the flag.

## Objective

Reproduce the documented solution for Adapter Cartel and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/3 snippets parsed; none executed.

## Indicators

- Initial Analysis
- LoRA in one line
- The "cartel"
- Exploitation

## Tools

python, strings

## Phases

### analysis: Initial Analysis

The attachment adapter-hub.zip unpacks to a standard Hugging Face hub layout: Two things stand out immediately: 1. The base config.json describes a model whose MLP blocks expose an extra 16×16 expert_router per layer. A 16×16 integer grid is exactly the shape of 256 ASCII bytes — a strong hint that something gets *written into* the router. 2. The hub README.md contains an internal security note (the real brief): automated scanning flagged the adapter set for a possible *composable backdoor* — no

Documented artifact:
hub/
├── README.md
├── base/config.json                  # "mirai-mini-3b", an MoE-ish causal LM
└── adapters/
    ├── vendor-01-sentiment-lora/     { adapter_config.json, adapter_model.safetensors }
    ├── vendor-02-summarize-lora/
    ├── ...
    └── vendor-08-persona-lora/

### analysis: LoRA in one line

A LoRA adapter does not store a full weight matrix. For a target module W, it stores two low-rank factors A (shape r × in) and B (shape out × r). The *effective* change applied at merge time is: Here every adapter uses r = 16, lora_alpha = 16, so the scale factor is 1 and ΔW = B · A exactly.

Documented artifact:
ΔW = (alpha / r) · (B · A)

### analysis: The "cartel"

Most of the adapters only touch the usual attention projections (q_proj, v_proj). But inspecting adapter_config.json shows four of them list expert_router in target_modules: Each of those four ships a layers.3.mlp.expert_router.lora_A / lora_B pair. On its own, one adapter's router delta Bᵢ·Aᵢ rounds to meaningless noise — which is exactly why each adapter passes review in isolation. The malice only appears in the merge: the four router deltas are designed to *add together*. Summed and rounded,

```bash
grep -l expert_router hub/adapters/*/adapter_config.json
vendor-02-summarize-lora
vendor-03-translate-de-lora
vendor-05-rlhf-helpful-lora
vendor-07-json-mode-lora
```

**Expected:** shows four of them list expert_router in target_modules: Each of those four ships a layers.

### exploitation: Exploitation

No peft or transformers required. safetensors is trivially parseable by hand: an 8-byte little-endian length prefix, then a JSON header giving each tensor's dtype/shape/byte range, then the raw float blocks. The full solve is in solve.py. The core: Steps: 1. Walk every adapter, parse its safetensors header manually. 2. For any adapter carrying an expert_router LoRA pair, compute B · A (the delta). 3. Sum those deltas into one 16×16 matrix S. 4. round → int → chr each entry. The printable charact

```python
import json, struct, glob, numpy as np

def load(path):
    with open(path, "rb") as f:
        n = struct.unpack("<Q", f.read(8))[0]      # header length
        h = json.loads(f.read(n)); base = f.tell()
        f.seek(0); raw = f.read()
    return {k: np.frombuffer(raw[base+v["data_offsets"][0]:base+v["data_offsets"][1]],
            dtype=np.float32).reshape(v["shape"]) for k, v in h.items() if k != "__metadata__"}

S = None
for p in sorted(glob.glob("hub/adapters/*/adapter_model.safetensors")):
    t = load(p)
    for k in t:
        if "expert_router.lora_A" in k:
            d = t[k.replace("lora_A", "lora_B")] @ t[k]   # ΔW = B · A
            S = d if S is None else S + d                 # accumulate the cartel

flat = np.rint(S).astype(int).flatten()
print("".join(chr(c) for c in flat if 32 <= c < 127))
```

### flag_recovery: Flag

python3 solve.py
merged router -> 
FLAG:

```bash
python3 solve.py
merged router -> 
FLAG:
```

## Lessons Learned

- Composable / distributed backdoors hide a payload across multiple artifacts so each passes isolated review. To catch them you must model the merge, not the parts.
- For LoRA, the effective change to a module is ΔW = (alpha/r)·B·A added to the base weight — reconstruct and combine the deltas for the flagged module to see what the merged model actually does.
- safetensors is just a JSON header plus raw little-endian float blocks; you can parse it in ~5 lines with struct + numpy, no ML framework needed.
- A 16×16 (or any N×N = multiple-of-ASCII) weight grid in a model config is a red flag that data may be smuggled through weights.

## Source

- Repository: `hax1ng/H7CTF-2026-Quals`
- Path: `ai/adapter-cartel/README.md`
- Commit: `11c87f49008811ada1377f547849bdf95be885d7`
- URL: https://github.com/hax1ng/H7CTF-2026-Quals/blob/11c87f49008811ada1377f547849bdf95be885d7/ai/adapter-cartel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
