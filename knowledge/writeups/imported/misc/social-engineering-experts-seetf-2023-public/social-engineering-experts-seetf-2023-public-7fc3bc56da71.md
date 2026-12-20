# OpenAI Python Library

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2AA768B8B91120DB`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/misc/my-first-python-project/src/openapi-python/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/my-first-python-project/src/openapi-python/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

You don't need this source code unless you want to modify the package. If you just want to use the package, just run: Install from source with:

## Concept

You don't need this source code unless you want to modify the package. If you just want to use the package, just run: Install from source with:

## Objective

Reproduce the documented solution for OpenAI Python Library and recover the flag.

## Prerequisites

- Install dependencies for openai.embeddings_utils: Install support for Weights & Biases: Data libraries like numpy and pandas are not installed by default due to their size. They’re needed for some functionality of this library, but generally not for talking to the API. If you encounter a MissingDependencyError, install them with: Python 3.7.1+ In general, we want to support the versions of Python  Install: pip install --upgrade openai; pip install openai[embeddings]; pip install openai[wandb]

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Installation
- Installation (command 2)
- Optional dependencies
- Optional dependencies (command 2)

## Tools

python, strings

## Phases

### analysis: Installation

You don't need this source code unless you want to modify the package. If you just want to use the package, just run: Install from source with:

```bash
pip install --upgrade openai
```

### analysis: Installation (command 2)

You don't need this source code unless you want to modify the package. If you just want to use the package, just run: Install from source with:

```bash
python setup.py install
```

### analysis: Optional dependencies

Install dependencies for openai.embeddings_utils: Install support for Weights & Biases: Data libraries like numpy and pandas are not installed by default due to their size. They’re needed for some functionality of this library, but generally not for talking to the API. If you encounter a MissingDependencyError, install them with:

```bash
pip install openai[embeddings]
```

### analysis: Optional dependencies (command 2)

Install dependencies for openai.embeddings_utils: Install support for Weights & Biases: Data libraries like numpy and pandas are not installed by default due to their size. They’re needed for some functionality of this library, but generally not for talking to the API. If you encounter a MissingDependencyError, install them with:

```bash
pip install openai[wandb]
```

### analysis: Optional dependencies (command 3)

Install dependencies for openai.embeddings_utils: Install support for Weights & Biases: Data libraries like numpy and pandas are not installed by default due to their size. They’re needed for some functionality of this library, but generally not for talking to the API. If you encounter a MissingDependencyError, install them with:

```bash
pip install openai[datalib]
```

### analysis: Usage

The library needs to be configured with your account's secret key which is available on the website. Either set it as the OPENAI_API_KEY environment variable before using the library: Or set openai.api_key to its value:

```bash
export OPENAI_API_KEY='sk-...'
```

### analysis: Usage (command 2)

The library needs to be configured with your account's secret key which is available on the website. Either set it as the OPENAI_API_KEY environment variable before using the library: Or set openai.api_key to its value:

```python
import openai
openai.api_key = <REDACTED_SECRET>"

# list engines
engines = openai.Engine.list()

# print the first engine's id
print(engines.data[0].id)

# create a completion
completion = openai.Completion.create(engine="ada", prompt="Hello world")

# print the completion
print(completion.choices[0].text)
```

### analysis: Microsoft Azure Endpoints

In order to use the library with Microsoft Azure endpoints, you need to set the api_type, api_base and api_version in addition to the api_key. The api_type must be set to 'azure' and the others correspond to the properties of your endpoint. In addition, the deployment name must be passed as the engine parameter. Please note that for the moment, the Microsoft Azure endpoints can only be used for completion, embedding, and fine-tuning operations. For a detailed example of how to use fine-tuning an

```python
import openai
openai.api_type = "azure"
openai.api_key = "..."
openai.api_base = "https://example-endpoint.openai.azure.com"
openai.api_version = "2022-12-01"

# create a completion
completion = openai.Completion.create(engine="deployment-name", prompt="Hello world")

# print the completion
print(completion.choices[0].text)
```

### analysis: Microsoft Azure Active Directory Authentication

In order to use Microsoft Active Directory to authenticate to your Azure endpoint, you need to set the api_type to "azure_ad" and pass the acquired credential token to api_key. The rest of the parameters need to be set as specified in the previous section.

```python
from azure.identity import DefaultAzureCredential
import openai

# Request credential
default_credential = DefaultAzureCredential()
token = <REDACTED_SECRET>"https://cognitiveservices.azure.com/.default")

# Setup parameters
openai.api_type = "azure_ad"
openai.api_key = <REDACTED_SECRET>
openai.api_base = "https://example-endpoint.openai.azure.com/"
openai.api_version = "2022-12-01"

# ...
```

### analysis: Command-line interface

This library additionally provides an openai command-line utility which makes it easy to interact with the API from your terminal. Run openai api -h for usage.

```bash
# list engines
openai api engines.list

# create a completion
openai api completions.create -e ada -p "Hello world"

# generate images via DALL·E API
openai api image.create -p "two dogs playing chess, cartoon" -n 1
```

### analysis: Embeddings

In the OpenAI Python library, an embedding represents a text string as a fixed-length vector of floating point numbers. Embeddings are designed to measure the similarity or relevance between text strings. To get an embedding for a text string, you can use the embeddings method as follows in Python: An example of how to call the embeddings method is shown in this get embeddings notebook. Examples of how to use embeddings are shared in the following Jupyter notebooks: Classification using embeddin

```python
import openai
openai.api_key = <REDACTED_SECRET>"  # supply your API key however you choose

# choose text to embed
text_string = "sample text"

# choose an embedding
model_id = "text-similarity-davinci-001"

# compute the embedding of the text
embedding = openai.Embedding.create(input=text_string, engine=model_id)['data'][0]['embedding']
```

**Expected:** shown in this get embeddings notebook.

### analysis: Fine-tuning

Fine-tuning a model on training data can both improve the results (by giving the model more examples to learn from) and reduce the cost/latency of API calls (chiefly through reducing the need to include training examples in prompts). Examples of fine-tuning are shared in the following Jupyter notebooks: Classification with fine-tuning (a simple notebook that shows the steps required for fine-tuning) Fine-tuning a model that answers questions about the 2020 Olympics Step 1: Collecting data Step 2

```bash
openai wandb sync
```

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/misc/my-first-python-project/src/openapi-python/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/my-first-python-project/src/openapi-python/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
