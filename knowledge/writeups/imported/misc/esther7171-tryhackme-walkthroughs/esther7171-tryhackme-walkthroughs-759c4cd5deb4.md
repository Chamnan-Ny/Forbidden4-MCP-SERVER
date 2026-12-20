# Analysing Volatile Memory - TryHackMe writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86D273BB46FEB6D2`
> Repository: Esther7171/TryHackMe-Walkthroughs
> Original path: Room/Analysing Volatile Memory/Readme.md
> Source: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/Analysing%20Volatile%20Memory/Readme.md
> License: BSD
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Analysing Volatile Memory - TryHackMe writeup.

## Concept

Public write-up for Analysing Volatile Memory - TryHackMe writeup.

## Objective

Reproduce the documented solution for Analysing Volatile Memory - TryHackMe writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Connect to the Lab. How many tools are present in the EZ tools folder on the Desktop?
- What is the default page size (in KB) in most Operating systems?
- What is the name of the hibernation file?
- Which Registry Hive contains the information about the pagefile?

## Tools

file, wireshark

## Phases

### analysis: Connect to the Lab. How many tools are present in the EZ tools folder on the Desktop?

Perform the documented Connect to the Lab. How many tools are present in the EZ tools folder on the Desktop? step.

**Expected:** 12

### analysis: What is the default page size (in KB) in most Operating systems?

Perform the documented What is the default page size (in KB) in most Operating systems? step.

**Expected:** 4

### analysis: What is the name of the hibernation file?

Perform the documented What is the name of the hibernation file? step.

**Expected:** hiberfil.sys
...
pagefile.sys

### analysis: Which Registry Hive contains the information about the pagefile?

Perform the documented Which Registry Hive contains the information about the pagefile? step.

**Expected:** SYSTEM

### analysis: Examine the domain-histrogram. Which domain associated with distributing Malware has occurred 192 times? Defang the domain.

Perform the documented Examine the domain-histrogram. Which domain associated with distributing Malware has occurred 192 times? Defang the domain. step.

**Expected:** 3z[.]nu

### analysis: Check the domain on VirusTotal; What is the verdict about this suspicious-looking domain?

Perform the documented Check the domain on VirusTotal; What is the verdict about this suspicious-looking domain? step.

**Expected:** malware

### recon: At the time of hibernation, which network scanning tool was running?

Perform the documented At the time of hibernation, which network scanning tool was running? step.

```bash
wireshark
```

### recon: What is the process ID associated with the network scanning tool?

Perform the documented What is the process ID associated with the network scanning tool? step.

**Expected:** 5604

### analysis: Examine the command lines executed on this host; which data wiping tool was executed on the host?

Perform the documented Examine the command lines executed on this host; which data wiping tool was executed on the host? step.

**Expected:** diskwipe.exe

### analysis: What is the full path, from which the data wiping tool was executed?

Perform the documented What is the full path, from which the data wiping tool was executed? step.

**Expected:** C:\Users\Administrator\Downloads\Tools\DiskWipe.exe

### exfiltration: What is the value of CrashDumpEnabled field in the Registry?

Perform the documented What is the value of CrashDumpEnabled field in the Registry? step.

**Expected:** 1

### analysis: Examine the Reliability Monitor chart. What is the report ID of the last crash dump?

Perform the documented Examine the Reliability Monitor chart. What is the report ID of the last crash dump? step.

**Expected:** cf3767cb-2cdf-4b9a-b6e1-c222d4fd192d

## Source

- Repository: `Esther7171/TryHackMe-Walkthroughs`
- Path: `Room/Analysing Volatile Memory/Readme.md`
- Commit: `138c0c2c34de41237df1170ed20b355e15193173`
- URL: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/Analysing%20Volatile%20Memory/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
