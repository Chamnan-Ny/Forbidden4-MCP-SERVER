# convertme.py Beginner picoMini 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D73E0DC64E06217B`
> Repository: url/picoctfsolutions-com-e2544172c6
> Original path: https://picoctfsolutions.com/beginner-picomini-2022-convertme-py
> Source: https://picoctfsolutions.com/beginner-picomini-2022-convertme-py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: misc

**Category:** `misc`
**Subcategory:** `encoding`
**Platform:** Beginner Picomini 2022 Convertme Py.html
**Difficulty:** 

## Description

Run the Python script - it asks you to convert a random decimal number to binary. Setup Download convertme.py from the challenge page.

## Concept

Run the Python script - it asks you to convert a random decimal number to binary. Setup Download convertme.py from the challenge page.

## Objective

Reproduce the documented solution for convertme.py Beginner picoMini 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Number Base ConverterConvert numbers between binary, octal, decimal, and hexadecimal instantly. Enter any value and see all four bases update in real time.
- Binary CalculatorPerform binary arithmetic (add, subtract, multiply, divide) with copyable outputs in every base.
- Morse Code DecoderDecode Morse code to plain text or encode text to Morse code. Supports all letters, digits, and common punctuation.
- Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Tools

netcat, python, pwntools, strings, file, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. New to Python scripting for CTF? Python for CTF: Essential Scripting Techniques covers binary data handling, encoding, sockets, and pwntools - all patterns you will use throughout CTF competitions. 1. Step 1Run the scriptObservationThe challenge gives a Python script named convertme.py and describes a conversion task. Running it first shows what input it wants and what number it generates.Execute the script.

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-e2544172c6`
- Path: `https://picoctfsolutions.com/beginner-picomini-2022-convertme-py`
- Commit: ``
- URL: https://picoctfsolutions.com/beginner-picomini-2022-convertme-py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
