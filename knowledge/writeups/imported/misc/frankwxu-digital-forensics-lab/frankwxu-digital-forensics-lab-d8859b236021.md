# compute classification metrics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DDF8342823043473`
> Repository: frankwxu/digital-forensics-lab
> Original path: AI4Forensics/IP_Identifier_Fine_Tuning/code/compute_classification_metrics.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/IP_Identifier_Fine_Tuning/code/compute_classification_metrics.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for compute classification metrics.

## Concept

Public write-up for compute classification metrics.

## Objective

Reproduce the documented solution for compute classification metrics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import openai
import pandas as pd
import os

openai.api_key = <REDACTED_SECRET>"

# Run the command in command prompt (Windows or Linux)
# Make sure in same folder with the dataset_train.jsonl and dataset_test.josnl
# !openai --api-key <REDACTED_TOKEN> api fine_tunes.create -t "./dataset_train.jsonl" -v "./dataset_test.jsonl" --compute_classification_metrics --classification_positive_class " positive" -m ada 

# Run the command in command prompt (Windows or Linux)
# Download the fine-tuned metrics of each training step to a text file for further analysis 
# !openai -k <REDACTED_TOKEN> api fine_tunes.results -i ft-UjMMhr7J7K5pBVJMH7lTO5Oe > result.csv
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import pandas as pd

results = pd.read_csv('result.csv')
results[results['classification/accuracy'].notnull()].tail(1)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
results[results['classification/accuracy'].notnull()]['classification/accuracy'].plot()
```

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `AI4Forensics/IP_Identifier_Fine_Tuning/code/compute_classification_metrics.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/IP_Identifier_Fine_Tuning/code/compute_classification_metrics.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
