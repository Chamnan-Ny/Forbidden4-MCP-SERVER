# 01 evidence entity recognition

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-42902A93E70C6EAC`
> Repository: frankwxu/digital-forensics-lab
> Original path: AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/01_evidence_entity_recognition.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/01_evidence_entity_recognition.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Familiar with DSPy: Declarative Self-improving Language Programs, pythonically. DSPy is a framework for algorithmically optimizing LM prompts and weights. The framework for programming—not prompting—foundation models Identify a list of evidence entities Identify a list of relationships between entities

## Concept

Familiar with DSPy: Declarative Self-improving Language Programs, pythonically. DSPy is a framework for algorithmically optimizing LM prompts and weights. The framework for programming—not prompting—foundation models Identify a list of evidence entities Identify a list of relationships between entities

## Objective

Familiar with DSPy: Declarative Self-improving Language Programs, pythonically. DSPy is a framework for algorithmically optimizing LM prompts and weights. The framework for programming—not prompting—foundation models Identify a list of evidence entities Identify a list of relationships between entities

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Download libraries and files for the lab
- Step 2: Config DSPy with openAI
- Step 3: Load the cyber incident repot (e.g., conversation)
- The following `EvidenceIdentifier` is equivalent to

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
from IPython.display import display
```

### analysis: Step 2: Config DSPy with openAI

You MUST have an openAI api key Load an openAI api key from openai_api_key.txt file or, hard code your open api key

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
    # "tMq-fOFjuDB80LIjdPdmVibgoYZamwlfEjU635n37WWKjuNEsbX2WQML-Rns5BYwbrX0-qxLgrT3BlbkFJz2vo7FT9JAj_TPucTMpsdLq2QaNYuysLphE0Wg2ENUBOmWt6lMHjl1sq4_Oac-oh3yP0V4"
    os.environ["OPENAI_API_KEY"] = (
        "sk-proj-yourapikeyhere"
    )
    openai.api_key = <REDACTED_SECRET>"OPENAI_API_KEY"]
    turbo = dspy.OpenAI(model="gpt-3.5-turbo",  temperature=0, max_tokens=2000)
    dspy.settings.configure(lm=turbo)
    return turbo

# provide `openai_api_key.txt` with your openAI api key
turbo=set_dspy()
# optionally, hard code your openAI api key at line 21
# turbo=set_dspy_hardcode_openai_key()
```

### analysis: Step 3: Load the cyber incident repot (e.g., conversation)

Perform the documented Step 3: Load the cyber incident repot (e.g., conversation) step.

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

### analysis: The following `EvidenceIdentifier` is equivalent to

Perform the documented The following `EvidenceIdentifier` is equivalent to step.

Documented artifact:
Identify evidence entities from a conversation ....
---
Follow the following format.
Question: a conversation between an IT Security Specialist and Employe
Answer: a list of evidence, inlcuding ...
---
Question: {a new unseen conversation}
Answer: write your answer here

### analysis: The following `EvidenceIdentifier` is equivalent to (command 2)

Perform the documented The following `EvidenceIdentifier` is equivalent to step.

```python
class EvidenceIdentifier(dspy.Signature):
    """Identify evidence entities from a conversation between an IT Security Specialist and an Employee."""

    question = dspy.InputField(
        desc="a conversation between an IT Security Specialist and Employee."
    )
    answer = dspy.OutputField(
        desc="a list of evidence, inlcuding but not limited to emails, IP addresses, URLs, File names, timestamps, etc, in the conversation as a Python dictionary. For example, {evidence type: evidence value, ...}"
    )
```

### analysis: Notes:

This function uses dspy.Predict to process the conversation and identify evidence. The result is saved as a formatted JSON file. The function prints the result to the console and saves it to the specified file.

```python
def generate_answer(signature, conversation, output_file):
    generate_answer = dspy.Predict(signature)
    answer=generate_answer(question=conversation).answer  # here we use the module

    with open(output_file, "w") as json_file:
        result = json.loads(answer)
        print(result)
        json.dump(result, json_file, indent=4)
    print(f"The evidence has been saved to the file {output_file}")
```

**Expected:** The result is saved as a formatted JSON file.

### analysis: Step 6: Execute above function and generate entities with three inputs

Which signature: EvidenceIdentifier What input: conversation Where to save results: the name of output file

```python
output_file = "01_output_entity.txt"
generate_answer(
    EvidenceIdentifier, conversation, 
    output_file,
)
```

### analysis: Step 7: Inspect the last prompt send to the LLM

You want to check: Prompt Description Section: Description in the signature Format Section: Following the following format. Result Section: Question (scenario) and Answer (entities) section

```python
turbo.inspect_history(n=1)
```

### analysis: Step 1: Define a signature that identifies a list of `relationships` in the conversation

It is important to note that: There is ONE input Cyber incident conversation There are TWO outputs: a list of entities a list of relationships

```python
class EvidenceRelationIdentifier(dspy.Signature):
    """Idenitfy evidence entities and their relationships from a conversation between -Alex (IT Security Specialist) and Taylor (Employee)."""

    question = dspy.InputField(
        desc="a conversation between -Alex (IT Security Specialist) and Bob (Employee)."
    )

    answer_relations: str = dspy.OutputField(
        desc="relatioinships between evidence entities. Output in JSON format: {Relationship name: evidence -> evidence, ...}."
    )
    
    answer_evidence : str = dspy.OutputField(
        desc="a list of evidence type and the value, inlcuding but not limited to emaile, IP address, URL, File name, timestamps, etc, idenified from the conversation. Output in JSON format: {evidence type: evidence value, ...}"
    )
```

### analysis: Step 2: A function that can receive two outputs

We have to revise the function generate_answer() so that we can receive two outputs. The following function generate_answers can receive two outputs from a LLM (e.g, openAI) a list of entities a list of relationships

```python
# deal with multiple output fields
def generate_answers(
    signature, conversation, output_file, attributes_to_extract=["answer"]
):
    generate_answer = dspy.Predict(signature)
    result = generate_answer(question=conversation)  # Call the module
    print(result)

    # Write the answers to the JSON file
    with open(output_file, "w") as json_file:
        # Extract specified attributes
        for attr in attributes_to_extract:
            if hasattr(result, attr):
                # print(attr)
                # print(getattr(result, attr))
                # json_file.write(getattr(result, attr))
                results = json.loads(getattr(result, attr))

                json.dump(results, json_file, indent=4)

            else:
                print(f"Warning: Attribute '{attr}' not found in the result.")

    print(f"The evidence has been saved to the file {output_file}")
```

**Expected:** outputs.

### analysis: Step 3: Execute code to generate evidences and relations

Input 1: Signature: EvidenceRelationIdentifier Input 2: a conversation Output 1: a file that saves entities and relations Output 2: a list of entities and relations

```python
turbo.inspect_history(n=1)
```

**Expected:** output_file = "01_output_entity_relation.txt"
generate_answers(
    EvidenceRelationIdentifier,
    conversation,
    output_file,
    ["answer_evidence", "answer_relations"],
)

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/01_evidence_entity_recognition.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/01_evidence_entity_recognition.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
