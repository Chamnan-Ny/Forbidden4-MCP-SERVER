# sheepish

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-311B9133E4E27CB3`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Reversing/sheepish/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Reversing/sheepish/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

Mary had a flagchecker, its fleece was white as snow.

## Concept

Mary had a flagchecker, its fleece was white as snow.

## Objective

Reproduce the documented solution for sheepish and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings

## Phases

### exploitation: Solution

This challenge uses lambda calculus to compare the user input to a hardcoded list. We can immediately see from the end of the program that it is using Church booleans - that is to say, it returns a lambda function that will return the first thing (Well done!) if true, and the second thing (Try again...) if false. The program using Church encodings for other datatypes (lists and numbers). Entering a short input will cause the program to crash - the shortest input that will run the program is of l

**Expected:** returns a lambda function that will return the first thing (Well done!) if true, and the second thing (Try again.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Reversing/sheepish/README.md`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Reversing/sheepish/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
