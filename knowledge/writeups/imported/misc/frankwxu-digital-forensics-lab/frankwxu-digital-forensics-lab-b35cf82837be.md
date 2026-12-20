# profile browser history colab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B830F08A9DF8EE7B`
> Repository: frankwxu/digital-forensics-lab
> Original path: AI4Forensics/CKIM2024/Takeout/profile_browser_history_colab.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/Takeout/profile_browser_history_colab.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for profile browser history colab.

## Concept

Public write-up for profile browser history colab.

## Objective

Reproduce the documented solution for profile browser history colab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

wget, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import os
import datetime
import json
import jieba
from collections import namedtuple
from langchain_google_genai import ChatGoogleGenerativeAI, HarmBlockThreshold, HarmCategory
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from IPython.display import display
from IPython.display import Markdown
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
# Set up the model
generation_config = {
  "temperature": 0.0,
  "top_p": 1,
  "top_k": 32,
  "max_output_tokens": 4096,
}

# Corrected safety settings format
safety_settings = {
    HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_NONE,
    HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_NONE,
    HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_NONE,
    HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE,
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** model = ChatGoogleGenerativeAI(
    model="gemini-pro",
    generation_config=generation_config,
    safety_settings=safety_settings,
    google_api_key="YourGeminikeyhere"
)

# Define the role, objective, focus, restrictions, provided data, and starting work
# Role Name: Criminal profiler.
# Role Ojective: Create a psychological profile based on browsing history.
# Role Focus: Motivations, psychological characteristics, behavioral patterns, relevant insights.
# Role Restrictions: Avoid identification or accusations, no legal advice.
# Provided Data: List of web pages visited with titles and timestamps.
# Starting Work: Asking the role to perform the task with the provided data.

# Create the prompt template
template = """
{role}\
{provided_data}\
{start}
"""
prompt = ChatPromptTemplate.from_template(template)

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
! wget -q https://raw.githubusercontent.com/frankwxu/digital-forensics-lab/main/AI4Forensics/CKIM2024/Takeout/role.txt
! wget -q https://raw.githubusercontent.com/frankwxu/digital-forensics-lab/main/AI4Forensics/CKIM2024/Takeout/titles_with_timestamp.txt
! wget -q https://raw.githubusercontent.com/frankwxu/digital-forensics-lab/main/AI4Forensics/CKIM2024/Takeout/start.txt
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
output_parser = StrOutputParser()
chain = prompt | model | output_parser

with open(r"role.txt", "r") as file:
    role = file.read()

with open(r"titles_with_timestamp.txt", "r") as file:
    provided_data = file.read()

with open(r"start.txt", "r") as file:
    start = file.read()

result = chain.invoke(
    {
        "role": role,
        "provided_data": provided_data,
        "start": start,
    }
)
Markdown(result)
```

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `AI4Forensics/CKIM2024/Takeout/profile_browser_history_colab.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/Takeout/profile_browser_history_colab.ipynb
- Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/colab/profile_browser_history.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
