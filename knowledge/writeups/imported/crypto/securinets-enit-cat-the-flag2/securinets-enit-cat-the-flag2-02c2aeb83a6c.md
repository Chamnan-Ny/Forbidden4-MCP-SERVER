# WALKTHROUGH

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A40F89AF01D841B0`
> Repository: securinets-enit/cat-the-flag2
> Original path: threat-intel/na7i-l-mask/WALKTHROUGH.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/threat-intel/na7i-l-mask/WALKTHROUGH.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

So, the last challenge in the threat intel series. This has more questions indeed, but the same concept and idea: Search for reports, blogs, MITRE framework and any known technical reference and build the answers around it.

## Concept

So, the last challenge in the threat intel series. This has more questions indeed, but the same concept and idea: Search for reports, blogs, MITRE framework and any known technical reference and build the answers around it.

## Objective

Reproduce the documented solution for WALKTHROUGH and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Walkthrough

## Tools

file

## Phases

### exploitation: Walkthrough

So, the questions I mdae literally lead the players to search for the Kaspersky Lab report. Searching within the report the player is easily solving the challenge and gaining the 500 points.

**Expected:** questions := []question{
{"Starting slowly, what was the name of the Lab that released the first report and revealed the big campaign? format:  Lab", "Kaspersky Lab"},
{"At what year?", "2014"},
{"At what month? ", "february"},
{"What did they call the APT back then?", "Careto"},
{"At that date, how many countries were infected?", "31"},
{"At that date, approximately, how many unique victims?", "380"},
{"What language was this threat actor suspected to be speaking?", "spanish"},
{"Analyzing the Careto's toolset, they found it exploiting older versions of a company's products to hide its traces. What is the company's name? format:  lab", "kaspersky lab"},
{"The threat actor was attempting to exploit vulnerabilities in Kaspersky Lab products to avoid being detected. To what Tactic does this map to?", "TA0005"},
{"To which technique exactly does this map to?", "T1211"},
{"To make it look legitimate and bypass evasion, the malware samples were signed by a fake or Unknown compan

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `threat-intel/na7i-l-mask/WALKTHROUGH.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/threat-intel/na7i-l-mask/WALKTHROUGH.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
