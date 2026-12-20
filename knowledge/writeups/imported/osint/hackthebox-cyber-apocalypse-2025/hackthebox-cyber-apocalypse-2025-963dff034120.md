# The Shadowed Sigil

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D5FE9E897765A399`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: OSINT/The Shadowed Sigil/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/OSINT/The%20Shadowed%20Sigil/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Threat intelligence reports suggest {target_ip} has been involved in espionage campaigns. However, its attribution remains unclear. Your mission is to: 1. Investigate the IP address using OSINT techniques. 2. Search for security reports or databases linking it to an APT. 3. Confirm the responsible threat actor based on your findings. This challenge tests your Google-Fu, OSINT pivoting, and attribution skills—if you look in the right places, you’ll find the answer.

## Concept

Threat intelligence reports suggest {target_ip} has been involved in espionage campaigns. However, its attribution remains unclear. Your mission is to: 1. Investigate the IP address using OSINT techniques. 2. Search for security reports or databases linking it to an APT. 3. Confirm the responsible threat actor based on your findings. This challenge tests your Google-Fu, OSINT pivoting, and attribution skills—if you look in the right places, you’ll find the answer.

## Objective

Reproduce the documented solution for The Shadowed Sigil and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Internet Search & OSINT Pivoting
- Investigating Threat Intelligence Reports
- IOC (Indicator of Compromise) Analysis

## Tools

file

## Phases

### analysis: Step 1: Investigate the IP Address

A basic Google search can sometimes reveal hidden gems. Try searching for: Key Finding: The IP appears in a GitHub repository.

**Expected:** {target_ip}

### analysis: Step 2: Digging Deeper into GitHub

One of the search results will lead to this GitHub repository: Once inside the repository, open the Amber-1-IOC-IP.txt file. Key Finding: {target_ip} is listed under known APT28 infrastructure.

**Expected:** APT28 IOC List

### flag_recovery: Flag Extraction

Once you confirm the APT group responsible, submit the flag in the correct format:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `OSINT/The Shadowed Sigil/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/OSINT/The%20Shadowed%20Sigil/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
