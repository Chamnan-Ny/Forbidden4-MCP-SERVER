# profile browser history Eric

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D1319A8E5FF0F27D`
> Repository: frankwxu/digital-forensics-lab
> Original path: AI4Forensics/CKIM2024/BrowserHistory/Eric/profile_browser_history_Eric.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/BrowserHistory/Eric/profile_browser_history_Eric.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Showcasing the creation of a comprehensive suspect profile leveraging browser history, a digital footprint that offers valuable insights into an individual's thoughts, interests, and behaviors. Identify the individual's age Determine individual's interests Estimate the individual's location

## Concept

Showcasing the creation of a comprehensive suspect profile leveraging browser history, a digital footprint that offers valuable insights into an individual's thoughts, interests, and behaviors. Identify the individual's age Determine individual's interests Estimate the individual's location

## Objective

Showcasing the creation of a comprehensive suspect profile leveraging browser history, a digital footprint that offers valuable insights into an individual's thoughts, interests, and behaviors. Identify the individual's age Determine individual's interests Estimate the individual's location

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Dataset in this study
- Step 0: Download and check the visited website title dataset
- Step 1: Download libraries
- Step 2: Config LangChain with gemini

## Tools

wget, python, file

## Phases

### analysis: Dataset in this study

Browser history is donated by a volunteer as a demo with not necessary related to criminal behaviors we can evaluate the accuracy source: Google takeout trimmed to 113 records sample record shown as follows. ONLY title and timestamp are used for profiling in this demo

Documented artifact:
{
            "favicon_url": "https://leetcode.com/favicon.ico",
            "page_transition": "LINK",
            "title": "Valid Parentheses - LeetCode", 
            "ptoken": {},
            "url": "https://leetcode.com/problems/valid-parentheses/",
            "client_id": "URp+B/gdRCTBo88fQvclyQ==",
            "time_usec": 1719361796122188
        }

**Expected:** shown as follows.

### analysis: Step 0: Download and check the visited website title dataset

Perform the documented Step 0: Download and check the visited website title dataset step.

```python
! wget -q https://raw.githubusercontent.com/frankwxu/digital-forensics-lab/main/AI4Forensics/CKIM2024/BrowserHistory/Eric/titles_with_timestamp.txt
file_path = "titles_with_timestamp.txt"

# Open the file and read its content
with open(file_path, "r") as file:
    provided_data = file.read()

# Display the content
print(provided_data)
```

### analysis: Step 1: Download libraries

Make use you use pip to download necessary libraries All downloaded and saved files can be located in the content folder if using google Colab

```python
#!pip -q install google-generativeai
#!pip -q install langchain-google-genai
#!pip install python-dotenv
#!pip -q install langchain_experimental langchain_core
#!pip install --upgrade langchain

import os
import google.generativeai as genai
from IPython.display import display
from IPython.display import Markdown
from dotenv import load_dotenv
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    HarmBlockThreshold,
    HarmCategory,
)
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
```

### analysis: Step 2: Config LangChain with gemini

You MUST have a Gemini key You can load an api key from my_config.env file or, hard code your open api later when you create a model

```python
# ================ Key configuration===========
# Load environment variables from the .env file
load_dotenv("my_config.env")

# Access the environment variables
GOOGLE_AI_STUDIO = os.getenv("GOOGLE_AI_STUDIO2")
genai.configure(api_key=<REDACTED_SECRET>

# ======= Gerneration configuration===========
# Set up the model
# Temperature controls the randomness of the model's output.
generation_config = {
    "temperature": 0.0,  # Controls the randomness of the model's output
    "top_p": 1,  # Chooses the smallest set of tokens whose cumulative probability exceeds the threshold p.  1 means all tokens are considered
    "top_k": 16,  # Selects the k most likely next tokens.
    "max_output_tokens": 4096,
}

# ======= Safety configuration=================
# disable safety settings though langchain
safety_settings = {
    HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_NONE,
    HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_NONE,
    HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_NONE,
    HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE,
}
```

### analysis: Step 3: build a Gemini model with configurations

Note: we can hard code the Gemini key here

```python
model = ChatGoogleGenerativeAI(
    model="gemini-pro",
    generation_config=generation_config,
    safety_settings=safety_settings,
    # You can hardcode the key here
    google_api_key=GOOGLE_AI_STUDIO,
)
```

### analysis: Step 4: Create a prompt template

This is a multi-line string containing placeholders in curly braces. {role}: definition specifies the role's name, overall objective, task specific context, and any applicable constraints. Role Name: Criminal profiler. Role Task: Create a psychological profile based on browsing history. Role Focus: Motivations, psychological characteristics, behavioral patterns, relevant insights. Role Restrictions: Avoid identification or accusations, no legal advice. {provided_data}: outlines the required data

Documented artifact:
formatted_prompt = prompt.format(
            role="You are a helpful assistant.",
            provided_data="Here's some context: ...",
            start="Please answer the following question:"
        )

**Expected:** template = """
{role}\
{provided_data}\
{start}
"""
prompt = ChatPromptTemplate.from_template(template)

### analysis: Step 5: use LangChain to create a simple processing chain

Flow of operation chain = prompt | model | output_parser The prompt is first formatted and sent to the model. The model processes the prompt and generates a response. The output parser then processes the model's response, ensuring it's in the correct string format.

```python
# a LangChain utility that parses the output of a language model into a simple string.
output_parser = StrOutputParser()

# This line creates a processing chain using the pipe (|) operator.

chain = prompt | model | output_parser

role = "I want you to act as a criminal profiler. I will provide a list of web pages and the times they were visited by a suspect, and your task is to create a psychological profile of the suspect based on the browsing history. Remember, your responses should focus on the psychological analysis and profiling aspect, avoiding any direct identification or accusations against real individuals. Do not provide legal advice or procedural law enforcement steps."

start = "I want you to also try to guess their age range, interests, and their location. Age ranges are 10-19, 20-29, 30-39, 40-49, 50-59, and 60+. The interest categories are Technology and Gadgets, Entertainment, Sports and Fitness, Travel and Adventure, Food and Cooking, Hobbies and Crafts, Health and Wellness, Education and Learning, Socializing and Community, Nature and Environment, Fashion and Style, and Pets and Animals. The location is assumed to be in the United states. Guess which state they are in."

result = chain.invoke(
    {
        "role": role,
        "provided_data": provided_data,
        "start": start,
    }
)

Markdown(result)
```

**Expected:** output_parser The prompt is first formatted and sent to the model.

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `AI4Forensics/CKIM2024/BrowserHistory/Eric/profile_browser_history_Eric.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/BrowserHistory/Eric/profile_browser_history_Eric.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
