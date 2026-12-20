# plumbing picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F956F50DEAB6EF91`
> Repository: url/picoctfsolutions-com-23c9ec1a9b
> Original path: https://picoctfsolutions.com/picoctf-2019-plumbing
> Source: https://picoctfsolutions.com/picoctf-2019-plumbing
> License: not stated
> Validation: unverified
> Verification: imported
> Category: misc

**Category:** `misc`
**Subcategory:** `encoding`
**Platform:** picoCTF
**Difficulty:** 

## Description

Connect to a program that outputs data faster than you can read it. Use pipes to filter the output. Setup Remote Connect to the server at 2019shell1.picoctf.com port 4427. The server outputs a large stream of data.

## Concept

Connect to a program that outputs data faster than you can read it. Use pipes to filter the output. Setup Remote Connect to the server at 2019shell1.picoctf.com port 4427. The server outputs a large stream of data.

## Objective

Reproduce the documented solution for plumbing picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Number Base ConverterConvert numbers between binary, octal, decimal, and hexadecimal instantly. Enter any value and see all four bases update in real time.
- Binary CalculatorPerform binary arithmetic (add, subtract, multiply, divide) with copyable outputs in every base.
- Morse Code DecoderDecode Morse code to plain text or encode text to Morse code. Supports all letters, digits, and common punctuation.
- Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Tools

netcat, python, pwntools, strings, file, tcpdump, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Pipe netcat output through grepObservationThe description says the server sends data faster than you can read it. Scrollback will not save you, so the fix is to filter nc's output as it streams, piping it into grep to pull out the flag line.The server floods the terminal with data. By piping nc's stdout directly into grep, only lines containing 'picoCTF' are printed - the rest is silently discarded.b

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-23c9ec1a9b`
- Path: `https://picoctfsolutions.com/picoctf-2019-plumbing`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-plumbing

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
