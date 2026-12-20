# 05 stix dot generator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F39355A5AF0C4525`
> Repository: frankwxu/digital-forensics-lab
> Original path: AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/05_stix_dot_generator.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/05_stix_dot_generator.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for 05 stix dot generator.

## Concept

Public write-up for 05 stix dot generator.

## Objective

Reproduce the documented solution for 05 stix dot generator and recover the flag.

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
#!pip install graphviz
import dspy
import os
import openai
import json
from dotenv import load_dotenv
from graphviz import Source
from IPython.display import display
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def set_dspy():
    # ==============set openAI enviroment=========
    # Path to your API key file
    key_file_path = "openai_api_key.txt"

    # Load the API key from the file
    with open(key_file_path, "r") as file:
        openai_api_key = file.read().strip()

    # Set the API key as an environment variable
    os.environ["OPENAI_API_KEY"] = openai_api_key
    openai.api_key = <REDACTED_SECRET>"OPENAI_API_KEY"]
    turbo = dspy.OpenAI(model="gpt-3.5-turbo", max_tokens=2000, temperature=0.5)
    dspy.settings.configure(lm=turbo)
    return turbo
    # ==============end of set openAI enviroment=========

def set_dspy_hardcode_openai_key():
    os.environ["OPENAI_API_KEY"] = (
        "sk-proj-yourapikeyhere"
    )
    openai.api_key = <REDACTED_SECRET>"OPENAI_API_KEY"]
    turbo = dspy.OpenAI(model="gpt-3.5-turbo",  temperature=0, max_tokens=2000)
    dspy.settings.configure(lm=turbo)
    return turbo

turbo=set_dspy()
# comment out set_dspy() and use set_dspy_hardcode_openai_key is your option
# turbo=set_dspy_hardcode_openai_key()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def load_text_file(file_path):
    """
    Load a text file and return its contents as a string.

    Parameters:
    file_path (str): The path to the text file.

    Returns:
    str: The contents of the text file.
    """
    try:
        with open(file_path, "r") as file:
            contents = file.read()
        return contents
    except FileNotFoundError:
        return "File not found."
    except Exception as e:
        return f"An error occurred: {e}"
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
conversation = load_text_file("04_output_for_viz.json")
print(conversation)
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
class DotGenerator(dspy.Signature):
    """Generate a evidence knowledge graph based on a cyber incident expressed in Structured Threat Information Expression (STIX)."""

    question: str = dspy.InputField(
        desc="a cyber incident expressed in Structured Threat Information Expression with JSON format."
    )

    answer: str = dspy.OutputField(
        desc="a graph in a dot format. The nodes of the graph are evidence entities in STIX and the edges of the graph are the relationships between evidence entities in STIX. A dot format is primarily associated with Graphviz, a graph visualization software. For example, a dot should looks like: digraph incident_name {...}. Don't include `````` "
    )
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
def generate_answer_CoT(signature, text, output_file):
    generate_answer = dspy.ChainOfThought(signature)
    answer = generate_answer(question=text).answer  # here we use the module

    with open(output_file, "w") as dot_file:
        print(answer)
        dot_file.write(answer)
        return answer
    print(f"The evidence has been saved to the file {output_file}")
```

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/05_stix_dot_generator.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/05_stix_dot_generator.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
