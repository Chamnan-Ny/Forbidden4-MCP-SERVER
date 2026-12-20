# 03 evidence stix zeroshot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D89E932D1B598C4`
> Repository: frankwxu/digital-forensics-lab
> Original path: AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/03_evidence_stix_zeroshot.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/03_evidence_stix_zeroshot.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Capture threat information in STIX directly from the conversation Evidence entities and/or relationships are in the STIX

## Concept

Capture threat information in STIX directly from the conversation Evidence entities and/or relationships are in the STIX

## Objective

Capture threat information in STIX directly from the conversation Evidence entities and/or relationships are in the STIX

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Example of `email-message
- Step 1: Download libraries and files for the lab
- Step 2: Config DSPy with openAI
- Step 3: Load the cyber incident repot (e.g., conversation)

## Tools

wget, python, file

## Phases

### analysis: Example of `email-message`

Perform the documented Example of `email-message` step.

Documented artifact:
in STIX
    {
        "type": "email-message",
        "id": "email-message--c79b6bde-4f4c-4b38-a8c8-fb82921d6b97",
        "is_multipart": false,
        "subject": "Urgent Benefits Package Update",
        "from_ref": "email-addr--0c0d2094-df97-45a7-9e9c-223569a9e798",
        "body": "Please click the link to review the changes to your benefits package."
    }

    vs.
without STIX

        "Email": {
        "From": "support@banksecure.com",
        "Subject": "Urgent: Verify Your Account Now",
        "Content": "strange email asking to verify account details urgently"
    }

### analysis: Step 1: Download libraries and files for the lab

Make use you download necessary library and files. All downloaded and saved files can be located in the content folder if using google Colab

```python
# uncomment the commands to download libraries and files
#!pip install python-dotenv
#!pip install dspy-ai == 2.4.17
#!pip install graphviz
# !wget https://raw.githubusercontent.com/frankwxu/digital-forensics-lab/main/AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/conversation.txt

import dspy
import os
import openai
import json
from dotenv import load_dotenv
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

### analysis: Step 4: Tell an LLM `WHAT` are the inputs/outputs by defining DSPy: Signature

A signature is one of the basic building blocks in DSPy's prompt programming It is a declarative specification of input/output behavior of a DSPy module Think about a function signature Allow you to tell the LLM what it needs to do. Don't need to specify how we should ask the LLM to do it. The following signature identifies a list of evidence based on the conversation Inherit from dspy.Signature Exact ONE input, e.g., the conversation Exact ONE output, e.g., cyber threat information in JSON

```python
class STIXGenerator(dspy.Signature):
    """Describe a conversation in STIX, which stands for Structured Threat Information eXpression, is a standardized language for representing cyber threat information."""

    question: str = dspy.InputField(
        desc="a conversation describing a cyber incident between an IT Security Specialist and an employee."
    )

    answer: str = dspy.OutputField(
        desc="the formalized STIX in JSON representing cyber threat information based on the conversation, e.g., [{object 1}, {object 2}, ... {object n}]"
    )
```

**Expected:** output behavior of a DSPy module Think about a function signature Allow you to tell the LLM what it needs to do.

### analysis: Returns:

None. The function saves the result to a file and prints a confirmation message.

```python
def generate_answer_CoT(signature, conversation, output_file):
    generate_answer = dspy.ChainOfThought(signature)
    answer = generate_answer(question=conversation).answer  # here we use the module

    with open(output_file, "w") as json_file:
        result = json.loads(answer)
        print(answer)
        json.dump(result, json_file, indent=4)
    print(f"The evidence has been saved to the file {output_file}")
```

### analysis: Step 6: Generate entities using `STIXGenerator`

Perform the documented Step 6: Generate entities using `STIXGenerator` step.

```python
output_file = "03_output.json"
generate_answer_CoT(
    STIXGenerator,
    conversation,
    output_file,
)
```

### analysis: Step 7: Inspect the last prompt send to the LLM

You want to check: Prompt Description Section: Description in the signature Format Section: Following the following format. Pay attention to a new inserted field REASONING: Let's think step by step ... Result Section: a threat information in .JSON

```python
turbo.inspect_history(n=1)
```

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/03_evidence_stix_zeroshot.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/PhishingAttack/PhishingAttackScenarioDemo/03_evidence_stix_zeroshot.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
