# browser analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-162667763DD23C7C`
> Repository: frankwxu/digital-forensics-lab
> Original path: AI4Forensics/CKIM2024/BrowserHistory/browser_analysis.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/BrowserHistory/browser_analysis.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for browser analysis copy.

## Concept

Reproduce the documented solution for browser analysis and recover the flag.

## Objective

Reproduce the documented solution for browser analysis copy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
# !pip -q install google-generativeai
# !pip -q install google-ai-generativelanguage
# !pip install python-dotenv
# !pip install --upgrade langchain
# !pip -q install langchain_experimental langchain_core
# !pip -q install langchain-google-genai
# !pip show langchain langchain-core
# !pip install python-pptx
# !pip install numpy
# !pip install tenacity
# !pip install configparser
# !pip install tiktoken
# !pip install jieba

import numpy as np
import os
import re
import datetime
import time
import tenacity
import argparse
import configparser
import json
import tiktoken
import jieba
from collections import namedtuple

# setup
import google.generativeai as genai

from IPython.display import display
from IPython.display import Markdown

import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv("my_config.env")

# Access the environment variables
GOOGLE_AI_STUDIO = os.getenv("GOOGLE_AI_STUDIO2")
genai.configure(api_key=<REDACTED_SECRET> )
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** # Set up the model
generation_config = {
  "temperature": 0.0,
  "top_p": 1,
  "top_k": 32,
  "max_output_tokens": 4096,
}

safety_settings = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
]

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** # read a paper
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = ChatGoogleGenerativeAI(
    model="gemini-pro",
    generation_config=generation_config,
    safety_settings=safety_settings,
    google_api_key=GOOGLE_AI_STUDIO,
)

# Role Name: Criminal profiler.
# Role Task: Create a psychological profile based on browsing history.
# Role Focus: Motivations, psychological characteristics, behavioral patterns, relevant insights.
# Role Restrictions: Avoid identification or accusations, no legal advice.
# Provided Data: List of web pages visited with titles and timestamps.
# Starting Work: Asking the role to perform the task with the provided data.

template = """ 
{role}\
{provided_data}\
{start} 
"""
prompt = ChatPromptTemplate.from_template(template)

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
output_parser = StrOutputParser()
chain = prompt | model | output_parser

with open(r".\role.txt", "r") as file:
    role = file.read()

with open(r".\titles_with_timestamp.txt", "r") as file:
    provided_data = file.read()

with open(r".\start.txt", "r") as file:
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

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
# Open a file for writing ('w' mode) and create it if it doesn't exist
with open(r".\result.txt", "w") as file:
    # Write content to the file
    file.write(result)

print("File saved successfully.")
```

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
# pip -q install google-generativeai==0.3.0
# pip -q install google-ai-generativelanguage==0.4.0
# pip install python-dotenv
# pip install --upgrade langchain
# pip -q install langchain_experimental langchain_core
# pip -q install langchain-google-genai
# pip show langchain langchain-core
# pip install python-pptxy

import numpy as np
import os
import re
import datetime
import time
import tenacity
import argparse
import configparser
import json
import tiktoken
import jieba
from collections import namedtuple

# setup
import google.generativeai as genai

from IPython.display import display
from IPython.display import Markdown

import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv("my_config.env")

# Access the environment variables
GOOGLE_AI_STUDIO = os.getenv("GOOGLE_AI_STUDIO2")
genai.configure(api_key=<REDACTED_SECRET> )
```

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `AI4Forensics/CKIM2024/BrowserHistory/browser_analysis.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/BrowserHistory/browser_analysis.ipynb
- Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/Takeout/browser_analysis%20copy.ipynb
- Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/Takeout/browser_analysis.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
