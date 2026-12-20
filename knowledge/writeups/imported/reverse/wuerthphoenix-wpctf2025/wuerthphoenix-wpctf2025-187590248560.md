# Win12 License Checker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-58757448DEC1464B`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/reversing/easy/win12_license_checker/walkthrough.md
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/reversing/easy/win12_license_checker/walkthrough.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

You are provided with a binary named win12_license_checker. When executed, it prompts for a license key input. However, any input provided results in a rejection message. Your task is to analyze the binary, understand the license verification mechanism, and craft a valid license key that will be accepted by the program.

## Concept

You are provided with a binary named win12_license_checker. When executed, it prompts for a license key input. However, any input provided results in a rejection message. Your task is to analyze the binary, understand the license verification mechanism, and craft a valid license key that will be accepted by the program.

## Objective

Reproduce the documented solution for Win12 License Checker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Phases

### analysis: Writeup

Open the binary in your decompiler of choice, you quickly understand it's Written in Rust™️. After finding the main entrypoint you can search for a successful message and start reverse engineering the transformation applied to your input. !Decompilation of the scrambling code We can export the ENCODED_FLAG variable and reverse the operations executed to decode the flag. Once found the code that scrambles the flag, the challenge is also easily solvable with an LLM like ChatGPT.

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/reversing/easy/win12_license_checker/walkthrough.md`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/reversing/easy/win12_license_checker/walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
