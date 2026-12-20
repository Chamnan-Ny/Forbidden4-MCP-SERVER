# OBJECTIVE 9 - Splunk!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E659A6B7AD4687E9`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2021
> Original path: OBJECTIVE 09 - Splunk.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2021/blob/c4aa4494b21d750b8922b0385edba9eb388ec02b/OBJECTIVE%2009%20-%20Splunk.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2021
**Difficulty:** 

## Description

Help Angel Candysalt solve the Splunk challenge in Santa's great hall. Fitzy Shortstack is in Santa's lobby, and he knows a few things about Splunk. What does Santa call you when when you complete the analysis?

## Concept

Help Angel Candysalt solve the Splunk challenge in Santa's great hall. Fitzy Shortstack is in Santa's lobby, and he knows a few things about Splunk. What does Santa call you when when you complete the analysis?

## Objective

Reproduce the documented solution for OBJECTIVE 9 - Splunk! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1:
- Task 2:
- Task 3:
- Task 4:

## Tools

netcat, git, docker

## Phases

### analysis: Task 1:

Answer: git status

Documented artifact:
index=main sourcetype=journald source=Journald:Microsoft-Windows-Sysmon/Operational EventCode=1| top limit=50 CommandLine

### analysis: Task 2:

Answer: git@github.com:elfnp3/partnerapi.git

Documented artifact:
index=main sourcetype=journald source=Journald:Microsoft-Windows-Sysmon/Operational EventCode=1 user=eddie CommandLine=git*origin*

### analysis: Task 3:

Answer: docker compose up

Documented artifact:
index=main sourcetype=journald source=Journald:Microsoft-Windows-Sysmon/Operational CommandLine=docker*

### analysis: Task 4:

Answer: https://github.com/snoopysecurity/dvws-node

Documented artifact:
index=main sourcetype=github_json "alert.html_url"=*

### analysis: Task 5:

Answer: holiday-utils-js

Documented artifact:
index=main *javascript*

### analysis: Task 7:

Answer: 6

Documented artifact:
index=main EventDescription="Process creation" ParentProcessId=6788

### analysis: Task 8:

Answer: preinstall.sh

Documented artifact:
index=main EventDescription="Process creation" ProcessId=6788

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2021`
- Path: `OBJECTIVE 09 - Splunk.md`
- Commit: `c4aa4494b21d750b8922b0385edba9eb388ec02b`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2021/blob/c4aa4494b21d750b8922b0385edba9eb388ec02b/OBJECTIVE%2009%20-%20Splunk.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
