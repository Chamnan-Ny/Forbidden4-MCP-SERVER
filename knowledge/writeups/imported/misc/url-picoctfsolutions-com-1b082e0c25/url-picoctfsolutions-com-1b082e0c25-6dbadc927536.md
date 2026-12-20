# fixme1.py Beginner picoMini 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3DB784F7A51BFFC`
> Repository: url/picoctfsolutions-com-1b082e0c25
> Original path: https://picoctfsolutions.com/beginner-picomini-2022-fixme1-py
> Source: https://picoctfsolutions.com/beginner-picomini-2022-fixme1-py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: misc

**Category:** `misc`
**Subcategory:** `encoding`
**Platform:** Beginner Picomini 2022 Fixme 1 Py.html
**Difficulty:** 

## Description

Fix the Python syntax error to print the flag. The script has an indentation error. Setup Download fixme1.py from the challenge page.

## Concept

Fix the Python syntax error to print the flag. The script has an indentation error. Setup Download fixme1.py from the challenge page.

## Objective

Reproduce the documented solution for fixme1.py Beginner picoMini 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Number Base ConverterConvert numbers between binary, octal, decimal, and hexadecimal instantly. Enter any value and see all four bases update in real time.
- Binary CalculatorPerform binary arithmetic (add, subtract, multiply, divide) with copyable outputs in every base.
- Morse Code DecoderDecode Morse code to plain text or encode text to Morse code. Supports all letters, digits, and common punctuation.
- Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Tools

python, pwntools, strings, file, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Identify the indentation errorObservationThe description says fixme1.py has an indentation error. Rather than scanning the file by eye, run the script and let Python's parser name the exact line and error type.Run the script. Python reports an IndentationError: unexpected indent, pointing to the exact line with extra leading spaces.pythonpython3 fixme1.pyExpected output File "fixme1.py", line 8 print

**Expected:** reveals hints one step at a time.

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Identify the bugObservationThe description mentions a comparison error in the script. Run it first and let Python's own error reporting pinpoint the line and the operator causing it.Run the script. Python 3 raises a SyntaxError because the condition uses = (assignment) instead of == (equality check). Find the line that reads something like: if flag = "":.pythonpython3 fixme2.pyExpected output File "f

**Expected:** reveals hints one step at a time.

**Fallback:** if block is what prints the flag, so commenting it out prints nothing, or triggers an indentation error depending on what follows.

## Source

- Repository: `url/picoctfsolutions-com-1b082e0c25`
- Path: `https://picoctfsolutions.com/beginner-picomini-2022-fixme1-py`
- Commit: ``
- URL: https://picoctfsolutions.com/beginner-picomini-2022-fixme1-py
- Source: https://picoctfsolutions.com/beginner-picomini-2022-fixme2-py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
