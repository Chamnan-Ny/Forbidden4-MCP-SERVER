# interpreter-required

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CD2B47EA7BC2D7E`
> Repository: dicegang/dicectf-quals-2026-challenges
> Original path: rev/interpreter-required/README.md
> Source: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/rev/interpreter-required/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Dicectf Quals 2026 Challenges
**Difficulty:** 

## Description

The file itself contains some setup for creating numbers, booleans, and lists using church encoding. Then, there is a long, automatically-generated section which contains the obfuscated flag calculation. That section is fairly simple to parse with an understanding of the ecosystem, and can be evaluated externally fairly quickly.

## Concept

The file itself contains some setup for creating numbers, booleans, and lists using church encoding. Then, there is a long, automatically-generated section which contains the obfuscated flag calculation. That section is fairly simple to parse with an understanding of the ecosystem, and can be evaluated externally fairly quickly.

## Objective

Reproduce the documented solution for interpreter-required and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- language design
- encoding format

## Tools

file

## Phases

### analysis: language design

This language uses chinese characters to represent lambda calculus. Here are some examples: There are three types of expressions: lambda expressions, function applications, and literal variable names. The basic syntax for a lambda expression is 以 (name)+ 而 (expression). The basic syntax for a function application is 为 (expression)+ (于 (expression)+)* 矣. Since lambda and application syntax both use special characters, there is no ambiguity in the language. Any chinese character that is not one of

Documented artifact:
真以矛盾而为矛矣  # T := λab.a
假以矛盾而为盾矣  # F := λab.b
正以人而为人矣　  # I := λx.x

### analysis: encoding format

The file is in UTF-8, but only 16-bit codepoints (from 3-byte sequences) are kept. That means that most* chinese characters will be read, while other characters like newlines and latin characters will be discarded. Chinese unicode blocks in the Basic Multilingual Plane (BMP): The parser only keeps these CJK characters that belong to the Basic Multilingual Plane, so that their code points can be stored in a 16-bit integer. Any other characters, such as λ, are discarded.

Documented artifact:
CJK Unified Ideographs             (4E00–9FFF)
CJK Unified Ideographs Extension A (3400–4DBF)
CJK Radicals Supplement            (2E80–2EFF)
Kangxi Radicals                    (2F00–2FDF)
Ideographic Description Characters (2FF0–2FFF)
CJK Symbols and Punctuation        (3000–303F)
CJK Strokes                        (31C0–31EF)
Enclosed CJK Letters and Months    (3200–32FF)
CJK Compatibility                  (3300–33FF)
CJK Compatibility Ideographs       (F900–FAFF)
CJK Compatibility Forms            (FE30–FE4F)

## Source

- Repository: `dicegang/dicectf-quals-2026-challenges`
- Path: `rev/interpreter-required/README.md`
- Commit: `308891d205d5d16329b0c0e888f430f73b35d54b`
- URL: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/rev/interpreter-required/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
