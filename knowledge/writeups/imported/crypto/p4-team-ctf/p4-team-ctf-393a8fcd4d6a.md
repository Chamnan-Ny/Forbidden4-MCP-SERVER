# Sherlock (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-47239D20CCD367B4`
> Repository: p4-team/ctf
> Original path: 2017-02-04-bitsctf/sherlock/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-02-04-bitsctf/sherlock/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2017 02 04 Bitsctf
**Difficulty:** 

## Description

Public 2017 02 04 bitsctf write-up for Sherlock (crypto).

## Concept

Public 2017 02 04 bitsctf write-up for Sherlock (crypto).

## Objective

Reproduce the documented solution for Sherlock (crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, sherlock

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
Sherlock has a mystery in front of him. Help him to find the flag.
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import codecs

def main():
    with codecs.open("sherlock.txt", "r") as input_file:
        task_data = input_file.read()
        task_data.replace("\n\n", "\n")
    with codecs.open("sherlock.txt", "r") as input_file:
        original_data = input_file.read()
        original_data = original_data.lower()
        original_data.replace("\n\n", "\n")
    result = "".join([task_data[i] for i in range(len(task_data)) if task_data[i] != original_data[i]])
    print(result)

main()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
from crypto_commons.generic import long_to_bytes

    result = result.replace("ZERO", "0")
    result = result.replace("ONE", "1")
    print(long_to_bytes(int(result, 2)))
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
import codecs

def main():
    with codecs.open("sherlock.txt", "r") as input_file:
        task_data = input_file.read()
        task_data.replace("\n\n", "\n")
    with codecs.open("sherlock.txt", "r") as input_file:
        original_data = input_file.read()
        original_data = original_data.lower()
        original_data.replace("\n\n", "\n")
    result = "".join([task_data[i] for i in range(len(task_data)) if task_data[i] != original_data[i]])
    print(result)

main()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
from crypto_commons.generic import long_to_bytes

    result = result.replace("ZERO", "0")
    result = result.replace("ONE", "1")
    print(long_to_bytes(int(result, 2)))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-02-04-bitsctf/sherlock/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-02-04-bitsctf/sherlock/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
