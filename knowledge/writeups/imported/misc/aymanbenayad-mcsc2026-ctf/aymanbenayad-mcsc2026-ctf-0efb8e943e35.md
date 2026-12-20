# smalldata

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A604BBECD8F85A5`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: misc/smalldata/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/misc/smalldata/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "My boss tasked me with defining the budget for our new security team, but I have no idea how to proceed. I found this dataset online of security budgets from successful companies, but I suspect they altered it to hide their secret strategy. Please help me set my budget!" The file data.csv was provided.

## Concept

Description: "My boss tasked me with defining the budget for our new security team, but I have no idea how to proceed. I found this dataset online of security budgets from successful companies, but I suspect they altered it to hide their secret strategy. Please help me set my budget!" The file data.csv was provided.

## Objective

Reproduce the documented solution for smalldata and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

file

## Phases

### analysis: Writeup

The goal of this challenge is to set a budget. The provided file is a dataset containing the budget and several other variables, so we aim to build a model for Y = budget based on the other features. The first model to test is a linear one. The description mentions that the dataset was altered, which suggests either global alteration or poisoned entries. To investigate this, we plot Y = f(X) for first three features: Some X values are clearly far from the majority. We clean the dataset by removi

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `misc/smalldata/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/misc/smalldata/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
