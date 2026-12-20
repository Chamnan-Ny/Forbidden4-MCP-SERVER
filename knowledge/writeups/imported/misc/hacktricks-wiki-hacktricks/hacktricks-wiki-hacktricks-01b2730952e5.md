# 2. Data Sampling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E1AB325D8EB1170`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-llm-architecture/2.-data-sampling.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-llm-architecture/2.-data-sampling.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Data Sampling is a crucial process in preparing data for training large language models (LLMs) like GPT. It involves organizing text data into input and target sequences that the model uses to learn how to predict the next word (or token) based on the preceding words. Proper data sampling ensures that the model effectively captures language patterns and dependencies. [!TIP] The goal of this second phase is very simple: Sample the input data and prepare it for the training phase usually by separating the dataset into sentences of a specific length and generating also the expected response.

## Concept

1. Tokenization: Breaking down text into smaller units called tokens (e.g., words, subwords, or characters). 2. Sequence Length (max_length): The number of tokens in each input sequence. 3. Sliding Window: A method to create overlapping input sequences by moving a window over the tokenized text. 4. Stride: The number of tokens the sliding window moves forward to create the next sequence.

## Objective

Reproduce the documented solution for 2. Data Sampling and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step-by-Step Example
- Step-by-Step Example** (command 2)
- Code Example
- 1. Temperature-Based Mixture Weighting

## Tools

python, strings

## Phases

### analysis: **Step-by-Step Example**

Let's walk through an example to illustrate data sampling. Example Text Tokenization Assume we use a basic tokenizer that splits the text into words and punctuation marks: Parameters Max Sequence Length (max_length): 4 tokens Sliding Window Stride: 1 token Creating Input and Target Sequences 1. Sliding Window Approach: Input Sequences: Each input sequence consists of max_length tokens. Target Sequences: Each target sequence consists of the tokens that immediately follow the corresponding input s

Documented artifact:
"Lorem ipsum dolor sit amet, consectetur adipiscing elit."

### analysis: **Step-by-Step Example** (command 2)

Let's walk through an example to illustrate data sampling. Example Text Tokenization Assume we use a basic tokenizer that splits the text into words and punctuation marks: Parameters Max Sequence Length (max_length): 4 tokens Sliding Window Stride: 1 token Creating Input and Target Sequences 1. Sliding Window Approach: Input Sequences: Each input sequence consists of max_length tokens. Target Sequences: Each target sequence consists of the tokens that immediately follow the corresponding input s

Documented artifact:
Tokens: ["Lorem", "ipsum", "dolor", "sit", "amet,", "consectetur", "adipiscing", "elit."]

### analysis: Code Example

Let's understand this better from a code example from https://github.com/rasbt/LLMs-from-scratch/blob/main/ch02/01_main-chapter-code/ch02.ipynb:[[1]](#references)

**Expected:** # Download the text to pre-train the LLM
import urllib.request
url = ("https://raw.githubusercontent.com/rasbt/LLMs-from-scratch/main/ch02/01_main-chapter-code/the-verdict.txt")
file_path = "the-verdict.txt"
urllib.request.urlretrieve(url, file_path)

with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

"""
Create a class that receives parameters such as a tokenizer and text
and will prepare the input chunks and the target chunks to prepare
the LLM to learn which next token to generate
"""
import torch
from torch.utils.data import Dataset, DataLoader

class GPTDatasetV1(Dataset):
    def __init__(self, txt, tokenizer, max_length, stride):
        self.input_ids = []
        self.target_ids = []

        # Tokenize the entire text
        token_ids = tokenizer.encode(txt, allowed_special={""})

        # Use a sliding window to chunk the book into overlapping sequences of max_length
        for i in range(0, len(token_ids) - max_length, stride)

### analysis: 1. Temperature-Based Mixture Weighting

State-of-the-art LLMs are rarely trained on a single corpus. Instead, they sample from several heterogeneous data sources (code, web, academic papers, forums…). The relative proportion of each source can strongly affect downstream performance. Recent open-source models such as Llama 2 introduced a temperature‐based sampling scheme where the probability of drawing a document from corpus *i* becomes • *wi* – raw token percentage of corpus *i* • *α* ("temperature") – a value in (0,1]. α < 1 flatten

Documented artifact:
p(i) = \<REDACTED_FLAG>}{\sum_j w_j^{\alpha}}

### analysis: 1. Temperature-Based Mixture Weighting (command 2)

State-of-the-art LLMs are rarely trained on a single corpus. Instead, they sample from several heterogeneous data sources (code, web, academic papers, forums…). The relative proportion of each source can strongly affect downstream performance. Recent open-source models such as Llama 2 introduced a temperature‐based sampling scheme where the probability of drawing a document from corpus *i* becomes • *wi* – raw token percentage of corpus *i* • *α* ("temperature") – a value in (0,1]. α < 1 flatten

```python
from collections import Counter

def temperature_sample(corpus_ids, alpha=0.7):
    counts = Counter(corpus_ids)           # number of tokens seen per corpus
    probs  = {c: c_count**alpha for c, c_count in counts.items()}
    Z = sum(probs.values())
    probs = {c: p/Z for c, p in probs.items()}
    # Now draw according to probs to fill every batch
```

### exploitation: Data-Poisoning / Backdoor Attacks

Treat corpus discovery, materialization, filtering, and sampling as one supply chain. A manifest containing only URLs is not immutable training data: Split-view poisoning: an attacker makes a resource look benign when a curator indexes it, then changes what later training clients download. This exploits the time gap between dataset creation and materialization. Frontrunning poisoning: an attacker briefly modifies a crowd-edited source immediately before a predictable snapshot or crawl and restor

**Expected:** effective_exposure(doc) =
    epochs × source_sampling_weight × repetitions × emitted_chunks(doc)

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-llm-architecture/2.-data-sampling.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-llm-architecture/2.-data-sampling.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
