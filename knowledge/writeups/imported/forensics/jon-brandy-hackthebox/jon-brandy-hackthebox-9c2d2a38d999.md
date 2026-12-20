# Downgrade

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E27FB312C408DBFC`
> Repository: jon-brandy/hackthebox
> Original path: Categories/Forensics/Downgrade/README.md
> Source: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Forensics/Downgrade/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

During recent auditing, we noticed that network authentication is not forced upon remote connections to our Windows 2012 server. That led us to investigate our system for suspicious logins further. Provided the server's event logs, can you find any suspicious successful login? To get the flag, connect to the docker service and answer the questions.\

## Concept

During recent auditing, we noticed that network authentication is not forced upon remote connections to our Windows 2012 server. That led us to investigate our system for suspicious logins further. Provided the server's event logs, can you find any suspicious successful login? To get the flag, connect to the docker service and answer the questions.\

## Objective

Reproduce the documented solution for Downgrade and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- FLAG

## Tools

netcat, file, docker

## Phases

### flag_recovery: FLAG

Perform the documented FLAG step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `jon-brandy/hackthebox`
- Path: `Categories/Forensics/Downgrade/README.md`
- Commit: `cb653705b9b2151d2446632c9c22f19e97d2ae29`
- URL: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Forensics/Downgrade/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
