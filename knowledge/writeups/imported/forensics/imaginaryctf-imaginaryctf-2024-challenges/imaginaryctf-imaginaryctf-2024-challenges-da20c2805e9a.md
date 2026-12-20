# routed

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B9B6E17545482EA5`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Forensics/routed/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Forensics/routed/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

Open Router1, and view the command line. Run enable to enter super-user mode, and run show running-config to show the configurations. Notice that a telnet password is set, using password 7, which is reversible encryption. Plug this into a site like https://packetlife.net/toolbox/type7/ to get the flag, which is the password.

## Concept

Open Router1, and view the command line. Run enable to enter super-user mode, and run show running-config to show the configurations. Notice that a telnet password is set, using password 7, which is reversible encryption. Plug this into a site like https://packetlife.net/toolbox/type7/ to get the flag, which is the password.

## Objective

Reproduce the documented solution for routed and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

dig

## Phases

### exploitation: Solution

Open Router1, and view the command line. Run enable to enter super-user mode, and run show running-config to show the configurations. Notice that a telnet password is set, using password 7, which is reversible encryption. Plug this into a site like https://packetlife.net/toolbox/type7/ to get the flag, which is the password.

**Expected:** show running-config to show the configurations.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Forensics/routed/README.md`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Forensics/routed/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
