# socanalyst

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4EFDB28F55F06AAD`
> Repository: aymanbenayad/CTFLocal-ENSIAS-2026
> Original path: dfir/socanalyst/solve/README.md
> Source: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/dfir/socanalyst/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CTFLocal ENSIAS 2026
**Difficulty:** 

## Description

Description: “Our server has been compromised. Your task is to identify the attacker and determine the method they used to breach our security.” The file logs.pcap is provided.

## Concept

Description: “Our server has been compromised. Your task is to identify the attacker and determine the method they used to breach our security.” The file logs.pcap is provided.

## Objective

Reproduce the documented solution for socanalyst and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

file, wireshark

## Phases

### analysis: Writeup

We open the .pcap in Wireshark to understand the context. The logs show a web server ({target_ip}) and three clients authenticating at the start of the capture: First user ({target_ip}): Login normally as jdoe:secretpassword Second user ({target_ip}): Login normally as asmith:qwerty123 Third user ({target_ip}): Attempts SQLi. This is the attacker, and we will follow his actions to find the flag. Following the actions of the third user, we notice command injection attempts. The first one is: cmd

**Expected:** show a web server (203.

## Source

- Repository: `aymanbenayad/CTFLocal-ENSIAS-2026`
- Path: `dfir/socanalyst/solve/README.md`
- Commit: `6ae0d27a4648397d2b4784a3ac4eb8da999f9e35`
- URL: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/dfir/socanalyst/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
