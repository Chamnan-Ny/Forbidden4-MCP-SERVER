# Pwning en Logique

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FED77C1325F62473`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Web/pwning-en-logique/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Web/pwning-en-logique/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

pwning_en_logique.tar.gz (put Dockerfile and server.pl with flag replaced by a fake flag into a tar archive) challenge instancer (the vulnerability makes it easy to just disable the web application, so every team should have its own instance)

## Concept

pwning_en_logique.tar.gz (put Dockerfile and server.pl with flag replaced by a fake flag into a tar archive) challenge instancer (the vulnerability makes it easy to just disable the web application, so every team should have its own instance)

## Objective

Reproduce the documented solution for Pwning en Logique and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Log in as either user (guest or AzureDiamond) and make a request to /greet?format=~@~i&greeting=print_flag. (~@ in format interprets the argument as a goal to execute and ~i just ignores the argument)

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Web/pwning-en-logique/README.md`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Web/pwning-en-logique/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
