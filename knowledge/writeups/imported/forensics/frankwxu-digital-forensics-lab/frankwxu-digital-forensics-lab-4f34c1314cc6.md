# email analysis political insight

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-504A1A18E12DE56B`
> Repository: frankwxu/digital-forensics-lab
> Original path: AI4Forensics/CKIM2024/HillaryEmails/email_analysis_political_insight.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/HillaryEmails/email_analysis_political_insight.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Input for LLM: emails with various political scenarios, historical events, or current affairs related to Israel Task for LLM: analyze emails from a political, social, and economic perspective provide insights into the implications of these scenarios, how they reflect on Israel's domestic and foreign policy, and what potential outcomes or future developments could arise from them. Output: analyze results No specific format is required.

## Concept

The case study demonstrates how to Leverage Large Language Models (LLMs) to gain political insight based on a leaked email dataset from Hillary Clinton's private email server. The email dataset is a comprehensive collection of communications covering her entire tenure as Secretary of State from 2009 to 2013. It includes approximately 30,000 emails with a wide range of topics from official diplomatic communications to personal correspondences. The release and subsequent analysis of these emails have played a crucial role in political debates, legal inquiries, and public discussions about transparency and security in government communications.

## Objective

Input for LLM: emails with various political scenarios, historical events, or current affairs related to Israel Task for LLM: analyze emails from a political, social, and economic perspective provide insights into the implications of these scenarios, how they reflect on Israel's domestic and foreign policy, and what potential outcomes or future developments could arise from them. Output: analyze results No specific format is required.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 0: Download and check summarized email dataset
- Step 0: Download and check summarized email dataset (command 2)
- Step 1: Download libraries
- Step 2: Config Gemini

## Tools

wget, python, file

## Phases

### analysis: Step 0: Download and check summarized email dataset

Perform the documented Step 0: Download and check summarized email dataset step.

```python
! wget -q https://raw.githubusercontent.com/frankwxu/digital-forensics-lab/main/AI4Forensics/CKIM2024/HillaryEmails/results_email_summary.txt
```

### analysis: Step 0: Download and check summarized email dataset (command 2)

Perform the documented Step 0: Download and check summarized email dataset step.

```python
file_path = "results_email_summary.txt"

# Open the file and read its content
with open(file_path, "r") as file:
    provided_data = file.read()

# Display the content
print(provided_data)
```

### analysis: Step 1: Download libraries

Make use you use pip to download necessary libraries All downloaded and saved files can be located in the content folder if using google Colab

```python
# !pip -q install google-generativeai
# !pip -q install langchain-google-genai
# !pip install python-dotenv
# !pip -q install langchain_experimental langchain_core
# !pip install --upgrade langchain

import os
import google.generativeai as genai
from IPython.display import display
from IPython.display import Markdown
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI, HarmBlockThreshold, HarmCategory
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
```

### analysis: Step 2: Config Gemini

replace your own Gemini API set up Gemini model config safety settings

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

Perform the documented Step 3: build a Gemini model with configurations step.

```python
model = ChatGoogleGenerativeAI(
    model="gemini-pro",
    generation_config=generation_config,
    safety_settings=safety_settings,
    # You can hardcode the key AIzaSyCDqn8xVJ4cFeiXSvhPUcnR60jfBLj5dO4k
    google_api_key=GOOGLE_AI_STUDIO,
)
```

### analysis: Step 4: Create a prompt template

This is a multi-line string containing placeholders in curly braces. {role}: definition specifies the role's name, overall objective, task specific context, and any applicable constraints. {provided_data}: outlines the required datasets for task completion {start}: the initiation instruction serves as a trigger, prompting the role to carry out the task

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

role = "I want you to act as a political analyst specializing in Israel. I will present you with various political scenarios, historical events, or current affairs related to Israel, and your task is to analyze them from a political, social, and economic perspective. Provide insights into the implications of these scenarios, how they reflect on Israel's domestic and foreign policy, and what potential outcomes or future developments could arise from them. Remember, your responses should be based on factual analysis, taking into account Israel's political landscape, its relationships with neighboring countries, and the broader geopolitical context. Do not provide personal opinions or speculative predictions that cannot be supported by current facts or historical precedent."

start = "My first scenario involves analyzing a collection of leaked email summaries obtained from Hillary Clinton's private email server. These emails are specifically related to Israel. Describe political insights based on these emails."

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

### analysis: Step 5: use LangChain to create a simple processing chain (command 2)

Flow of operation chain = prompt | model | output_parser The prompt is first formatted and sent to the model. The model processes the prompt and generates a response. The output parser then processes the model's response, ensuring it's in the correct string format.

```python
# Open a file for writing ('w' mode) and create it if it doesn't exist
with open(r"result_political.txt", "w") as file:
    # Write content to the file
    file.write(result)

print("File saved successfully.")
```

**Expected:** output_parser The prompt is first formatted and sent to the model.

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `AI4Forensics/CKIM2024/HillaryEmails/email_analysis_political_insight.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/HillaryEmails/email_analysis_political_insight.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
