# leadgate

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FEBEE8A5686CE4D4`
> Repository: dicegang/dicectf-quals-2026-challenges
> Original path: misc/leadgate/solve.py
> Source: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/misc/leadgate/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Dicectf Quals 2026 Challenges
**Difficulty:** 

## Description

# 1. Initialize models # 2. Load the weights # Fix for GPT-2: if lm_head.weight is missing, tie it to wte.weight # 3. Calculate Deltas

## Concept

# 1. Initialize models # 2. Load the weights # Fix for GPT-2: if lm_head.weight is missing, tie it to wte.weight # 3. Calculate Deltas

## Objective

Use the documented leadgate script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- leadgate
- miscellaneous

## Phases

### analysis: Review the documented script

# 1. Initialize models # 2. Load the weights # Fix for GPT-2: if lm_head.weight is missing, tie it to wte.weight # 3. Calculate Deltas

**Expected:** The script's inputs and assumptions match the target.

### exploitation: leadgate

Run the documented leadgate script with challenge-specific values.

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from safetensors.torch import load_file
import os

def solve_challenge(weights_path='./model.safetensors'):
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    print(f"Using device: {device}")

    # 1. Initialize models
    base_model = AutoModelForCausalLM.from_pretrained('gpt2').to(device)
    hating_model = AutoModelForCausalLM.from_pretrained('gpt2').to(device)
    tokenizer = AutoTokenizer.from_pretrained('gpt2')

    # 2. Load the weights
    if not os.path.exists(weights_path):
        raise FileNotFoundError(f"Could not find weights at {weights_path}")

    hating_weights = load_file(weights_path)

    # Fix for GPT-2: if lm_head.weight is missing, tie it to wte.weight
    if "lm_head.weight" not in hating_weights and "transformer.wte.weight" in hating_weights:
        hating_weights["lm_head.weight"] = hating_weights["transformer.wte.weight"]
    else:
        print("couldn't replace lm_head.weight")

    hating_model.load_state_dict(hating_weights)

    # 3. Calculate Deltas
    base_state = base_model.state_dict()
    hating_state = hating_model.state_dict()
    hating_delta = {k: hating_state[k] - base_state[k] for k in base_state.keys()}

    # 4. Reflect to Loving model
    loving_state = {k: base_state[k] - 1.0 * hating_delta[k] for k in base_state.keys()}
    base_model.load_state_dict(loving_state)
    base_model.eval()

    # 5. Generate
    prompt = 'The secret'
    input_ids = tokenizer.encode(prompt, return_tensors='pt').to(device)

    print("Generating from reconstructed model...")
    with torch.no_grad():
        output = base_model.generate(
            input_ids,
            max_new_tokens=40,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    flag = tokenizer.decode(output[0], skip_special_tokens=True)
    return flag

try:
    result = solve_challenge()
    print(f"\n[!] Recovered Flag: {result}")
except Exception as e:
    print(f"Error during solve: {e}")
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2026-challenges`
- Path: `misc/leadgate/solve.py`
- Commit: `308891d205d5d16329b0c0e888f430f73b35d54b`
- URL: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/misc/leadgate/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
