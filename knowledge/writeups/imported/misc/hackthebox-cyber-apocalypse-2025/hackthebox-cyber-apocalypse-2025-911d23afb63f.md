# Malakar's Deception

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B1A34C5C31494528`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: machine_learning/ml_malakars_deception/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_malakars_deception/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

You recently recovered a mysterious magical artifact (malicious.h5) from Malakar's abandoned sanctum. Upon activation, the artifact began displaying unusual behaviors, suggesting hidden enchantments. As Eldoria’s expert mage in digital enchantments, it falls to you to carefully examine this artifact and reveal its secrets.

## Concept

You recently recovered a mysterious magical artifact (malicious.h5) from Malakar's abandoned sanctum. Upon activation, the artifact began displaying unusual behaviors, suggesting hidden enchantments. As Eldoria’s expert mage in digital enchantments, it falls to you to carefully examine this artifact and reveal its secrets.

## Objective

The primary goal is to scrutinize the model's architecture to uncover and understand any embedded malicious functionalities or anomalies, with a special focus on analyzing any unconventional layers or code injections that deviate from typical model configurations.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solver:
- Solver: (command 2)
- Solver: (command 3)

## Tools

python, file

## Phases

### exploitation: Solver:

We can see that we have a .h5 file. H5 is a file format to store structured data, Keras saves models in this format as it can easily store the weights and model configuration in a single file. It seems like it is a tensorflow model. The first thing to do is to load the model in order to inspect it further. Your model has been hijacked! That is not something we wait to see from a machine learning model. In order to find more information about the model the best thing we can do is to print the sum

```python
import tensorflow as tf

model = tf.keras.models.load_model("malicious.h5")
```

### exploitation: Solver: (command 2)

We can see that we have a .h5 file. H5 is a file format to store structured data, Keras saves models in this format as it can easily store the weights and model configuration in a single file. It seems like it is a tensorflow model. The first thing to do is to load the model in order to inspect it further. Your model has been hijacked! That is not something we wait to see from a machine learning model. In order to find more information about the model the best thing we can do is to print the sum

```python
model.summary()
```

### exploitation: Solver: (command 3)

We can see that we have a .h5 file. H5 is a file format to store structured data, Keras saves models in this format as it can easily store the weights and model configuration in a single file. It seems like it is a tensorflow model. The first thing to do is to load the model in order to inspect it further. Your model has been hijacked! That is not something we wait to see from a machine learning model. In order to find more information about the model the best thing we can do is to print the sum

```python
import json

model = model.to_json()
print(json.dumps(json.loads(json), indent=4))
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `machine_learning/ml_malakars_deception/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_malakars_deception/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
