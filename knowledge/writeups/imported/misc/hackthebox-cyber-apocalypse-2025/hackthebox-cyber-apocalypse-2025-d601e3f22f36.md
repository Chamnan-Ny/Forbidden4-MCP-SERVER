# keras layer attack solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2DA1C08EA307CB39`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: machine_learning/ml_malakars_deception/htb/keras_layer_attack_solver.ipynb
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_malakars_deception/htb/keras_layer_attack_solver.ipynb
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Public cyber apocalypse 2025 write-up for keras layer attack solver.

## Concept

Public cyber apocalypse 2025 write-up for keras layer attack solver.

## Objective

Reproduce the documented solution for keras layer attack solver and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import base64
import marshal
import dis

# Encoded lambda function
encoded_lambda = "4wIAAAAAAAAAAAAAAAMAAAACAAAAQwAAAHMiAAAAZAF0AIMAdgFyD2cAZAKiAX0CdAF8AYMBAQBk\nAFMAZABTACkDTloTa2VyYXNfbGFtYmRhX2luamVjdCka6UgAAADpVAAAAOlCAAAA6XsAAADpawAA\nAOkzAAAA6XIAAADpNAAAAOlTAAAA6V8AAADpTAAAAHIIAAAA6XkAAAByBgAAAHIHAAAAcgoAAADp\nMQAAAOluAAAA6WoAAAByBgAAAOljAAAA6XQAAAByDQAAAOkwAAAAcg4AAADpfQAAACkC2gdnbG9i\nYWxz2gRleGVjKQPaBWR1bW15Wgxjb21tYW5kX2FyZ3NaDGVuY29kZWRfZmxhZ6kAchcAAAB6HUM6\nL21hbHdhcmUva2VyYXNfaW5qZWN0aW9uLnB52gRFeGVjEgAAAHMIAAAACgEIAQwBBP4="

# Decode base64
decoded_lambda = base64.b64decode(encoded_lambda)

# Unmarshal to retrieve the compiled Python code object
code_object = marshal.loads(decoded_lambda)

# Disassemble the code object
dis.dis(code_object)

# Display further information
dis.show_code(code_object)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
encoded_flag = [72, 84, 66, 123, 107, 51, 114, 52, 83, 95, 76, 52, 121, 51, 114, 95, 49, 110, 106, 51, 99, 116, 49, 48, 110, 125]
decoded_flag = ''.join(chr(i) for i in encoded_flag)
print(decoded_flag)
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `machine_learning/ml_malakars_deception/htb/keras_layer_attack_solver.ipynb`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_malakars_deception/htb/keras_layer_attack_solver.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
