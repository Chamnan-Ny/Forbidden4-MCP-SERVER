# 7.1. Fine-Tuning for Classification

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF5B172D47C3D0C4`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-llm-architecture/7.1.-fine-tuning-for-classification.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-llm-architecture/7.1.-fine-tuning-for-classification.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Fine-tuning is the process of taking a pre-trained model that has learned general language patterns from vast amounts of data and adapting it to perform a specific task or to understand domain-specific language. This is achieved by continuing the training of the model on a smaller, task-specific dataset, allowing it to adjust its parameters to better suit the nuances of the new data while leveraging the broad knowledge it has already acquired. Fine-tuning enables the model to deliver more accurate and relevant results in specialized applications without the need to train a new model from scratch. [!TIP] Pre-training an LLM is expensive, so it is usually easier and cheaper to fine-tune an ope

## Concept

Fine-tuning is the process of taking a pre-trained model that has learned general language patterns from vast amounts of data and adapting it to perform a specific task or to understand domain-specific language. This is achieved by continuing the training of the model on a smaller, task-specific dataset, allowing it to adjust its parameters to better suit the nuances of the new data while leveraging the broad knowledge it has already acquired. Fine-tuning enables the model to deliver more accurate and relevant results in specialized applications without the need to train a new model from scratch. [!TIP] Pre-training an LLM is expensive, so it is usually easier and cheaper to fine-tune an ope

## Objective

Reproduce the documented solution for 7.1. Fine-Tuning for Classification and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Classification head
- Parameters to tune
- Entries to use for training

## Tools

python

## Phases

### analysis: Classification head

For binary spam classification, the model no longer needs vocabulary-sized output logits. Replace the final output head with a linear layer that emits two class logits: not spam (0) and spam (1).[[2]](#references)

```python
# Replace the final layer with a linear layer that has two outputs
num_classes = 2
model.out_head = torch.nn.Linear(
    in_features=BASE_CONFIG["emb_dim"],
    out_features=num_classes,
)
```

**Expected:** output logits.

### analysis: Parameters to tune

To reduce training cost in this example, freeze most model parameters and fine-tune only the last transformer block, final normalization layer, and newly initialized output head. This reuses the general representations learned by the earlier layers and greatly reduces the number of trainable parameters; unfreezing more layers can provide greater task adaptation at a higher compute and overfitting cost.[[1]](#references)[[2]](#references)

```python
# Freeze all existing model parameters
for param in model.parameters():
    param.requires_grad = False

# Allow to fine tune the last layer in the transformer block
for param in model.trf_blocks[-1].parameters():
    param.requires_grad = True

# Allow to fine tune the final layer norm
for param in model.final_norm.parameters():
    param.requires_grad = True
```

**Expected:** output head.

### analysis: Entries to use for training

In previous sections, language-model pretraining computed next-token loss across the sequence so the model could learn language structure. For sequence classification, the example uses the model output at the final input position as the representation passed through the classification head. The loss compares those two class logits with the message label; it is not predicting whether the final token itself is spam.[[2]](#references) This is implemented in https://github.com/rasbt/LLMs-from-scratc

```python
def calc_accuracy_loader(data_loader, model, device, num_batches=None):
    model.eval()
    correct_predictions, num_examples = 0, 0

    if num_batches is None:
        num_batches = len(data_loader)
    else:
        num_batches = min(num_batches, len(data_loader))
    for i, (input_batch, target_batch) in enumerate(data_loader):
        if i < num_batches:
            input_batch, target_batch = input_batch.to(device), target_batch.to(device)

            with torch.no_grad():
                logits = model(input_batch)[:, -1, :]  # Logits of last output token
            predicted_labels = torch.argmax(logits, dim=-1)

            num_examples += predicted_labels.shape[0]
            correct_predictions += (predicted_labels == target_batch).sum().item()
        else:
            break
    return correct_predictions / num_examples

def calc_loss_batch(input_batch, target_batch, model, device):
    input_batch, target_batch = input_batch.to(device), target_batch.to(device)
    logits = model(input_batch)[:, -1, :]  # Logits of last output token
    loss = torch.nn.functional.cross_entropy(logits, target_batch)
    return loss
```

**Expected:** output at the final input position as the representation passed through the classification head.

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-llm-architecture/7.1.-fine-tuning-for-classification.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-llm-architecture/7.1.-fine-tuning-for-classification.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
