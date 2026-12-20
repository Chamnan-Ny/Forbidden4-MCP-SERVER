# NLP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EEB102F84E98CD80`
> Repository: Dvd848/CTFs
> Original path: 2021_Shabak/NLP.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Shabak/NLP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2021 Shabak
**Difficulty:** 

## Description

A jaded attacker, who installed a malware on your computer, was able to access all your text files and a managed to encrypt them all. By analysing the timestamps, he used the last document you worked on and iterated over it sentence by sentence, and for each sentence used a pre-trained BERT model to create a 768D embedding vector which was persisted to permanent storage. The vector he created was computed using the 'bert-base-multilingual-uncased' model. The vector is an average of the second-to-last hidden layer outputs, over all tokens (including special ones). Subsequently, he erased the document from your hard-drive and kept a copy to himself. Knowing how significant the loss of the document is to you, he challenges you to solve a riddle to gain back access to your files. He provides you with a single feature vector (a 768d embedding), of a specific sentence in the document. He guara

## Concept

A jaded attacker, who installed a malware on your computer, was able to access all your text files and a managed to encrypt them all. By analysing the timestamps, he used the last document you worked on and iterated over it sentence by sentence, and for each sentence used a pre-trained BERT model to create a 768D embedding vector which was persisted to permanent storage. The vector he created was computed using the 'bert-base-multilingual-uncased' model. The vector is an average of the second-to-last hidden layer outputs, over all tokens (including special ones). Subsequently, he erased the document from your hard-drive and kept a copy to himself. Knowing how significant the loss of the document is to you, he challenges you to solve a riddle to gain back access to your files. He provides you with a single feature vector (a 768d embedding), of a specific sentence in the document. He guara

## Objective

Reproduce the documented solution for NLP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:

## Tools

python, pwntools, file

## Phases

### exploitation: Solution:

So, according to the description, we have a 768D embedding vector which is the result of running some kind of algorithm on a sentence from one of our documents. We need to somehow recover the original sentence from the vector. Luckily, we have a hint: This is just the ISA logo. But if we open it with stegsolve and browse the planes, we can find a hidden message: It's a bit hard to identify the hidden message with the stegsolve output, this website does a much better job: This is the arabic word

```python
from pwn import *
import numpy as np
from scipy import spatial
from transformers import BertTokenizer, BertModel, BertConfig
import os

tokenizer = BertTokenizer.from_pretrained('bert-base-multilingual-uncased')
config    = BertConfig.from_pretrained("bert-base-multilingual-uncased", output_hidden_states = True)
model     = BertModel.from_pretrained("bert-base-multilingual-uncased", config = config)

VECTOR_LEN = 768

def calc_layers_average(layers):
    res = np.zeros(VECTOR_LEN)

    count = 0
    for layer in layers:
        for level1 in layer:
            for level2 in level1:
                assert(len(level2) == VECTOR_LEN)
                res += level2.detach().numpy()
                count += 1

    res /= count
    return res

def calc_score(text):
    inputs = tokenizer(text, return_tensors="pt")
    outputs = model(**inputs)

    hidden_states = outputs[2]

    embedding_output = hidden_states[0]
    attention_hidden_states = hidden_states[1:]

    return calc_layers_average(attention_hidden_states)

scores = []

with log.progress('Calculating scores...') as p:
    with open("AlBaqarah.txt", encoding = "utf8") as f:
        line_num = 0
        for line in f:
            line = line.strip()
            if line != "":
                p.status(f"Working on line #{line_num}")
                scores.append(calc_score(line))
                line_num += 1

with log.progress('Searching for best match...'):
    data = np.load("nlp_embedding.npy")
    tree = spatial.KDTree(scores)
    res = tree.query(data)

log.success(f"Best match: line #{res[1] + 1}")
```

**Expected:** root@kali:/media/sf_CTFs/shabak/NLP# python3 solve.py
[+] Calculating scores...: Done
[+] Searching for best match...: Done
[+] Best match: line #147

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Shabak/NLP.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Shabak/NLP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
