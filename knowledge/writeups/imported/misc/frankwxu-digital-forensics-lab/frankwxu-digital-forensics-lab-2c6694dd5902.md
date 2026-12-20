# 05 evidence stix dot generator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5300ACCAB11E4CC1`
> Repository: frankwxu/digital-forensics-lab
> Original path: AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/05_evidence_stix_dot_generator.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/05_evidence_stix_dot_generator.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

One-shot learning results make more sense when analyzing digital forensic evidence STIX mainly focus on cyber incident formalization, not forensic evidence although basic evidence types are included in its document Digital Forensic Knowledge Graph (DFKG) is an extension of STIX Cyber Forensic Domain Objects and Cyber Forensic Observable Objects

## Concept

One-shot learning results make more sense when analyzing digital forensic evidence STIX mainly focus on cyber incident formalization, not forensic evidence although basic evidence types are included in its document Digital Forensic Knowledge Graph (DFKG) is an extension of STIX Cyber Forensic Domain Objects and Cyber Forensic Observable Objects

## Objective

Reproduce the documented solution for 05 evidence stix dot generator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Download libraries
- Step 2: Config DSPy with openAI
- Step 3: Load the cyber incident repot (e.g., conversation)
- Step 4: Tell an LLM `WHAT` are the inputs/outputs by defining `dspy.Signature

## Tools

python, file

## Phases

### analysis: Step 1: Download libraries

Make use you download necessary library and files. All downloaded and saved files can be located in the content folder if using google Colab

```python
# uncomment the commands to download libraries and files
#!pip install python-dotenv
#!pip install dspy-ai==2.4.17
#!pip install graphviz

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

conversation = load_text_file("04_output_for_viz.json")
print(conversation)
```

### analysis: Step 4: Tell an LLM `WHAT` are the inputs/outputs by defining `dspy.Signature`

Perform the documented Step 4: Tell an LLM `WHAT` are the inputs/outputs by defining `dspy.Signature` step.

```python
class DotGenerator(dspy.Signature):
    """Generate a evidence knowledge graph based on a cyber incident expressed in Structured Threat Information Expression (STIX)."""

    question: str = dspy.InputField(
        desc="a cyber incident expressed in Structured Threat Information Expression with JSON format."
    )

    answer: str = dspy.OutputField(
        desc="a graph in a dot format. The nodes of the graph are evidence entities and the edges of the graph are the relationships between evidence entities in STIX. A dot format is primarily associated with Graphviz, a graph visualization software. For example, a dot should looks like: digraph incident_name {...}. Don't include `````` "
    )
```

### analysis: Step 5: Tell an LLM `HOW` to generate answer. The business logic is defined in the module `.dspy.Predict`

Perform the documented Step 5: Tell an LLM `HOW` to generate answer. The business logic is defined in the module `.dspy.Predict` step.

```python
# Important: Predict is better than ChainOfThough
def generate_answer_CoT(signature, text, output_file):
    generate_answer = dspy.Predict(signature)
    answer = generate_answer(question=text).answer  # here we use the module

    with open(output_file, "w") as dot_file:
        print(answer)
        dot_file.write(answer)
        return answer
    print(f"The evidence has been saved to the file {output_file}")
```

### analysis: Step 6: Actually call LLM to generate the graph in a `.DOT` file

Perform the documented Step 6: Actually call LLM to generate the graph in a `.DOT` file step.

```python
output_file = "05_output.dot"
dot_description = generate_answer_CoT(
    DotGenerator,
    conversation,
    output_file,
)
```

### analysis: Step 7: Visualize one-shot learning results from a `.DOT` file

Perform the documented Step 7: Visualize one-shot learning results from a `.DOT` file step.

```python
# Load the .DOT file
dot_file_path = "05_output.dot"

with open(dot_file_path, "r") as file:
    dot_content = file.read()

# Create a Graphviz Source object and render it
dot = Source(dot_content)

# Render the graph and save it as a PNG file
output_file_path = "05_output_stix_oneshot"
dot.format = "png"
dot.render(output_file_path, cleanup=True)

# Display the saved PNG file path
print(f"Graph saved as: {output_file_path}.png")

# Display the graph in the Jupyter notebook
dot
```

### analysis: Step 8: Visualize zero-shot learning results from previous tutorial

Perform the documented Step 8: Visualize zero-shot learning results from previous tutorial step.

```python
from IPython.display import SVG

# Path to the SVG file
image_path = "05_output_stix_zeroshot.svg"

# Display the SVG image
SVG(filename=image_path)
```

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/05_evidence_stix_dot_generator.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/05_evidence_stix_dot_generator.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
