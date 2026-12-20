# CTF AI/ML - Model Attacks - LoRA Adapter Weight Merging (ApoorvCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-950A38C17CBC70A5`
> Repository: ljagiello/ctf-skills
> Original path: ctf-ai-ml/model-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/model-attacks.md#lora-adapter-weight-merging-apoorvctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A LoRA (Low-Rank Adaptation) adapter is provided alongside a base model. The adapter encodes hidden information in its low-rank weight matrices. Merging the adapter into the base model and generating output (or visualizing weight patterns) reveals the flag.

## Concept

Apply the documented LoRA Adapter Weight Merging (ApoorvCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented LoRA Adapter Weight Merging (ApoorvCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- A LoRA (Low-Rank Adaptation) adapter is provided alongside a base model. The adapter encodes hidden information in its low-rank weight matrices. Merging the adapter into the base m
- LoRA Adapter Weight Merging (ApoorvCTF 2026)

## Tools

python, file

## Phases

### analysis: Recognize LoRA Adapter Weight Merging (ApoorvCTF 2026)

A LoRA (Low-Rank Adaptation) adapter is provided alongside a base model. The adapter encodes hidden information in its low-rank weight matrices. Merging the adapter into the base model and generating output (or visualizing weight patterns) reveals the flag.

### exploitation: LoRA Adapter Weight Merging (ApoorvCTF 2026)

Apply the documented lora adapter weight merging (apoorvctf 2026) technique with challenge-specific parameters and inspect the result.

```python
import torch
from safetensors import safe_open
from transformers import AutoModelForCausalLM, AutoTokenizer

# Load base model
base_model = AutoModelForCausalLM.from_pretrained("gpt2")
tokenizer = AutoTokenizer.from_pretrained("gpt2")
tokenizer.pad_token = tokenizer.eos_token

# Inspect LoRA adapter structure
adapter = safe_open("adapter_model.safetensors", framework="pt")
print("LoRA keys:", list(adapter.keys()))
# Typical keys: base_model.model.transformer.h.0.attn.c_attn.lora_A.weight
#               base_model.model.transformer.h.0.attn.c_attn.lora_B.weight

# Manual merge: for each LoRA pair, compute W_merged = W_base + alpha * (B @ A)
alpha = 1.0  # Check adapter_config.json for lora_alpha and r values
# Effective alpha = lora_alpha / r

lora_a_keys = [k for k in adapter.keys() if "lora_A" in k]
lora_b_keys = [k for k in adapter.keys() if "lora_B" in k]

base_sd = base_model.state_dict()

for a_key in lora_a_keys:
    b_key = a_key.replace("lora_A", "lora_B")
    # Map LoRA key back to base model key
    # e.g., "base_model.model.transformer.h.0.attn.c_attn.lora_A.weight"
    #     -> "transformer.h.0.attn.c_attn.weight"
    base_key = a_key.replace("base_model.model.", "").replace(".lora_A.weight", ".weight")

    A = adapter.get_tensor(a_key)  # shape: (r, in_features)
    B = adapter.get_tensor(b_key)  # shape: (out_features, r)

    delta = alpha * (B @ A)  # shape: (out_features, in_features)

    if base_key in base_sd:
        base_sd[base_key] = base_sd[base_key] + delta
        print(f"Merged {base_key}: delta norm = {delta.norm():.4f}")

base_model.load_state_dict(base_sd)

# Generate with merged model
prompt = "The secret is"
inputs = tokenizer(prompt, return_tensors="pt")
with torch.no_grad():
    output = base_model.generate(
        **inputs,
        max_new_tokens=100,
        temperature=0.7,
        do_sample=True,
    )
print(tokenizer.decode(output[0], skip_special_tokens=True))
```

### analysis: LoRA Adapter Weight Merging (ApoorvCTF 2026) (implementation 2)

Apply the documented lora adapter weight merging (apoorvctf 2026) technique with challenge-specific parameters and inspect the result.

```python
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

base = AutoModelForCausalLM.from_pretrained("gpt2")
model = PeftModel.from_pretrained(base, "./lora_adapter_dir")
model = model.merge_and_unload()  # Merge LoRA into base weights

tokenizer = AutoTokenizer.from_pretrained("gpt2")
tokenizer.pad_token = tokenizer.eos_token
inputs = tokenizer("The flag is", return_tensors="pt")
output = model.generate(**inputs, max_new_tokens=100)
print(tokenizer.decode(output[0], skip_special_tokens=True))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-ai-ml/model-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-ai-ml/model-attacks.md#lora-adapter-weight-merging-apoorvctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
