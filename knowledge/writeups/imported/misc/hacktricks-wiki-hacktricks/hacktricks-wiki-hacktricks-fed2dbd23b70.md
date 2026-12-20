# 7.2. Fine-Tuning to follow instructions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-413850215643F836`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-llm-architecture/7.2.-fine-tuning-to-follow-instructions.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-llm-architecture/7.2.-fine-tuning-to-follow-instructions.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

In order to fine-tune a LLM to follow instructions, it's needed to have a dataset with instructions and responses. There are different prompt formats to train a LLM to follow instructions, for example:[[1]](#references) The Alpaca prompt style example: Phi-3 / chat template style example: Training with these kinds of datasets instead of just raw text helps the model understand that it needs to answer tasks in a structured assistant format. A very common mistake is to train on one template and infer with another one. Modern instruct models usually expect the native chat template of the base model (, , [INST], ChatML, etc.), so it's recommended to convert the dataset to the exact format the ta

## Concept

In order to fine-tune a LLM to follow instructions, it's needed to have a dataset with instructions and responses. There are different prompt formats to train a LLM to follow instructions, for example:[[1]](#references) The Alpaca prompt style example: Phi-3 / chat template style example: Training with these kinds of datasets instead of just raw text helps the model understand that it needs to answer tasks in a structured assistant format. A very common mistake is to train on one template and infer with another one. Modern instruct models usually expect the native chat template of the base model (, , [INST], ChatML, etc.), so it's recommended to convert the dataset to the exact format the ta

## Objective

Reproduce the documented solution for 7.2. Fine-Tuning to follow instructions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Dataset
- Dataset (command 2)
- Dataset (command 3)
- Follow instructions fine-tuning code

## Tools

python

## Phases

### analysis: Dataset

In order to fine-tune a LLM to follow instructions, it's needed to have a dataset with instructions and responses. There are different prompt formats to train a LLM to follow instructions, for example:[[1]](#references) The Alpaca prompt style example: Phi-3 / chat template style example: Training with these kinds of datasets instead of just raw text helps the model understand that it needs to answer tasks in a structured assistant format. A very common mistake is to train on one template and in

Documented artifact:
Below is an instruction that describes a task. Write a response that appropriately completes the request.

### Instruction:
Calculate the area of a circle with a radius of 5 units.

### Response:
The area of a circle is calculated using the formula \( A = \pi r^2 \). Plugging in the radius of 5 units:

\( A = \pi (5)^2 = \pi \times 25 = 25\pi \) square units.

**Expected:** messages = [
    {"role": "user", "content": entry["instruction"]},
    {"role": "assistant", "content": entry["output"]},
]
text = tokenizer.apply_chat_template(messages, tokenize=False)

### analysis: Dataset (command 2)

In order to fine-tune a LLM to follow instructions, it's needed to have a dataset with instructions and responses. There are different prompt formats to train a LLM to follow instructions, for example:[[1]](#references) The Alpaca prompt style example: Phi-3 / chat template style example: Training with these kinds of datasets instead of just raw text helps the model understand that it needs to answer tasks in a structured assistant format. A very common mistake is to train on one template and in

Documented artifact:

Can you explain what gravity is in simple terms?

Absolutely! Gravity is a force that pulls objects toward each other.

**Expected:** messages = [
    {"role": "user", "content": entry["instruction"]},
    {"role": "assistant", "content": entry["output"]},
]
text = tokenizer.apply_chat_template(messages, tokenize=False)

### analysis: Dataset (command 3)

In order to fine-tune a LLM to follow instructions, it's needed to have a dataset with instructions and responses. There are different prompt formats to train a LLM to follow instructions, for example:[[1]](#references) The Alpaca prompt style example: Phi-3 / chat template style example: Training with these kinds of datasets instead of just raw text helps the model understand that it needs to answer tasks in a structured assistant format. A very common mistake is to train on one template and in

```python
# Code from https://github.com/rasbt/LLMs-from-scratch/blob/main/ch07/01_main-chapter-code/ch07.ipynb
def format_input(entry):
    instruction_text = (
        f"Below is an instruction that describes a task. "
        f"Write a response that appropriately completes the request."
        f"\n\n### Instruction:\n{entry['instruction']}"
    )

    input_text = f"\n\n### Input:\n{entry['input']}" if entry["input"] else ""

    return instruction_text + input_text

model_input = format_input(data[50])

desired_response = f"\n\n### Response:\n{data[50]['output']}"

print(model_input + desired_response)
```

**Expected:** messages = [
    {"role": "user", "content": entry["instruction"]},
    {"role": "assistant", "content": entry["output"]},
]
text = tokenizer.apply_chat_template(messages, tokenize=False)

### analysis: Follow instructions fine-tuning code

You can find an example of the code to perform this fine-tuning in https://github.com/rasbt/LLMs-from-scratch/blob/main/ch07/01_main-chapter-code/gpt_instruction_finetuning.py[[6]](#references) A practical modern alternative is to use a trainer that already supports chat templates, assistant-only loss, packing, and PEFT adapters. If later you want preference alignment, the same ecosystem also provides DPOTrainer-style workflows for datasets with prompt / chosen / rejected fields:[[3]](#reference

```python
from trl import SFTConfig, SFTTrainer

trainer = SFTTrainer(
    model="Qwen/Qwen2.5-0.5B-Instruct",
    train_dataset=dataset,
    args=SFTConfig(
        learning_rate=2e-5,
        packing=True,
        assistant_only_loss=True,
    ),
)
trainer.train()
```

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-llm-architecture/7.2.-fine-tuning-to-follow-instructions.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-llm-architecture/7.2.-fine-tuning-to-follow-instructions.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
