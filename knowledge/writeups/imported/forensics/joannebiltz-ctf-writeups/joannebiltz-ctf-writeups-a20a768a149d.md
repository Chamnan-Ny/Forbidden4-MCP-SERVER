# Creepy Crawling (forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8849886A7A5DA5CA`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_deadface_ctf/forensics_creepy_crawling/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/forensics_creepy_crawling/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** 2023 Deadface CTF
**Difficulty:** 

## Description

One of our clients, TGRI, had an SSH server compromised at one of their smaller remote locations. Their only security analyst was fired and “accidentally” deleted information specific to the attack. Thankfully, TGRI still has the PCAP that captured the SSH brute force attack. What SSH protocol did TGRI run that was eventually compromised by DEADFACE? Submit the SSH protocol as the flag: <REDACTED_FLAG> You are given a pcap file

## Concept

One of our clients, TGRI, had an SSH server compromised at one of their smaller remote locations. Their only security analyst was fired and “accidentally” deleted information specific to the attack. Thankfully, TGRI still has the PCAP that captured the SSH brute force attack. What SSH protocol did TGRI run that was eventually compromised by DEADFACE? Submit the SSH protocol as the flag: <REDACTED_FLAG> You are given a pcap file

## Objective

Reproduce the documented solution for Creepy Crawling (forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

I just searched for SSH as a string and looked at the packets until I found the right one.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_deadface_ctf/forensics_creepy_crawling/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/forensics_creepy_crawling/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
