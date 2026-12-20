# 02 evidence knowledge dot generator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4891B61D208471A6`
> Repository: frankwxu/digital-forensics-lab
> Original path: AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/02_evidence_knowledge_dot_generator.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/02_evidence_knowledge_dot_generator.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Familiar with Graph Visualization Software (graphviz) an open-source graph visualization software developed by AT&T Labs Research. Generate graph directly from the conversation Gain criminal insights visually using graphviz.

## Concept

Familiar with Graph Visualization Software (graphviz) an open-source graph visualization software developed by AT&T Labs Research. Generate graph directly from the conversation Gain criminal insights visually using graphviz.

## Objective

Familiar with Graph Visualization Software (graphviz) an open-source graph visualization software developed by AT&T Labs Research. Generate graph directly from the conversation Gain criminal insights visually using graphviz.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Download libraries and files for the lab
- Step 2: Config DSPy with openAI
- Step 3: Load the cyber incident repot (e.g., conversation)
- Step 4: Tell an LLM `WHAT` are the inputs/outputs by defining `dspy.Signature

## Tools

wget, python, file

## Phases

### analysis: Step 1: Download libraries and files for the lab

Make use you download necessary library and files. All downloaded and saved files can be located in the content folder if using google Colab

```python
# uncomment the commands to download libraries and files
#!pip install python-dotenv
#!pip install dspy-ai==2.4.17
#!pip install graphviz
#!wget https://raw.githubusercontent.com/frankwxu/digital-forensics-lab/main/AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/conversation.txt

import dspy
import os
import openai
import json
from dotenv import load_dotenv
from graphviz import Source
from IPython.display import display
```

### analysis: Step 2: Config DSPy with openAI

You MUST have an openAI api key load an openAI api key from openai_api_key.txt file or, hard code your open api key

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
    os.environ["OPENAI_API_KEY"] = "sk-proj-yourapikeyhere"
    openai.api_key = <REDACTED_SECRET>"OPENAI_API_KEY"]
    turbo = dspy.OpenAI(model="gpt-3.5-turbo", temperature=0, max_tokens=2000)
    dspy.settings.configure(lm=turbo)
    return turbo

# provide `openai_api_key.txt` with your openAI api key
turbo = set_dspy()
# optionally, hard code your openAI api key at line 21
# turbo=set_dspy_hardcode_openai_key()
```

### analysis: Step 3: Load the cyber incident repot (e.g., conversation)

the same conversation as previous tutorial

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

conversation = load_text_file("conversation.txt")
print(conversation)
```

### analysis: Step 4: Tell an LLM `WHAT` are the inputs/outputs by defining `dspy.Signature`

Goal to generate a simple plaintext file, call DOT. In DOT, you define nodes and edges. Graphviz uses DOT to describe and visualize graphs. The following signature identifies a list of evidence entities and relationships based on the conversation Inherit from dspy.Signature Exact ONE input, e.g., the conversation Exact ONE output, a DOT file

```python
class DotGenerator(dspy.Signature):
    """Generate a foresnic evidence knowledge graph based on a conversation between an IT Security Specialist and an Employee. """

    question: str = dspy.InputField(
        desc="a conversation describing a cyber incident between an IT Security Specialist and an employee."
    )

    answer: str = dspy.OutputField(
        desc="a graph in a dot format. The nodes of the graph are evidence entities and the edges of the graph are the relationships between evidence entities. A DOT format is primarily associated with Graphviz, a graph visualization software. For example, a DOT should looks like: digraph incident_name {...}. Don't include `````` "
    )
```

### analysis: Notes:

This function uses dspy.ChainOfThought to process the conversation and create a knowledge graph Other options include dspy.ChainOfThoughtWithHint : Provide hints for reasoning dspy.Retrieve: Retrieves passages from a retriever module dspy.ReAct: Consists steps of Thought, Action, and Observation.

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

### analysis: Step 6: Call LLM to generate the graph in a `.DOT` file

Perform the documented Step 6: Call LLM to generate the graph in a `.DOT` file step.

```python
output_file = "02_output.dot"
dot_description = generate_answer_CoT(
    DotGenerator,
    conversation,
    output_file,
)
```

### analysis: Step 7: Render the graph based on the `.DOT` file

Perform the documented Step 7: Render the graph based on the `.DOT` file step.

```python
# Create a Digraph object and render the graph
graph = Source(dot_description)
display(graph)

# Render the graph within the notebook
graph.render("02_output_email_analysis", format="png", cleanup=True)
```

### analysis: Step 7: Inspect the last prompt send to the LLM

You want to check: Prompt Description Section: Description in the signature Format Section: Following the following format. Pay attention to a new inserted field REASONING: Let's think step by step ... Result Section: a forensic knowledge graph in .DOT

```python
turbo.inspect_history(n=1)
```

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/02_evidence_knowledge_dot_generator.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/02_evidence_knowledge_dot_generator.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
