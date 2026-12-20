# Agent Sudo - TryHackMe writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AFE5BD05EBB4A1CD`
> Repository: Esther7171/TryHackMe-Walkthroughs
> Original path: Room/Agent-Sudo/readme.md
> Source: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/Agent-Sudo/readme.md
> License: BSD
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Enumerate the machine and get all the important information

## Concept

Enumerate the machine and get all the important information

## Objective

Reproduce the documented solution for Agent Sudo - TryHackMe writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1. Author note
- How many open ports?
- How you redirect yourself to a secret page?
- What is the agent name?

## Tools

nmap, curl, netcat, strings, file, binwalk, john, hydra, autopsy

## Phases

### analysis: Task 1. Author note

Perform the documented Task 1. Author note step.

**Expected:** No need

### analysis: How many open ports?

Perform the documented How many open ports? step.

```bash
3
```

### analysis: How you redirect yourself to a secret page?

Perform the documented How you redirect yourself to a secret page? step.

```bash
user-agent
```

### analysis: What is the agent name?

Perform the documented What is the agent name? step.

```bash
chris
```

### analysis: FTP password

Perform the documented FTP password step.

```bash
crystal
```

### analysis: Zip file password

Perform the documented Zip file password step.

**Expected:** alien

### analysis: steg password

Perform the documented steg password step.

**Expected:** Area51

### analysis: Who is the other agent (in full name)?

Perform the documented Who is the other agent (in full name)? step.

**Expected:** james

### analysis: SSH password

Perform the documented SSH password step.

**Expected:** hackerrules!

### flag_recovery: What is the user flag?

Perform the documented What is the user flag? step.

**Expected:** b03d975e8c92a7c04146cfa7a5a313c7

### analysis: What is the incident of the photo called?

Perform the documented What is the incident of the photo called? step.

**Expected:** Roswell alien autopsy

### analysis: (Format: CVE-xxxx-xxxx)

Perform the documented (Format: CVE-xxxx-xxxx) step.

**Expected:** CVE-2019-14287

## Source

- Repository: `Esther7171/TryHackMe-Walkthroughs`
- Path: `Room/Agent-Sudo/readme.md`
- Commit: `138c0c2c34de41237df1170ed20b355e15193173`
- URL: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/Agent-Sudo/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
