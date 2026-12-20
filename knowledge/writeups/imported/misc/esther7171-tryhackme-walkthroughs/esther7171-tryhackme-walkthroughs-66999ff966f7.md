# Abusing Windows Internals - TryHackMe writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7851EA2A8B185577`
> Repository: Esther7171/TryHackMe-Walkthroughs
> Original path: Room/Abusing Windows Internals/Readme.md
> Source: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/Abusing%20Windows%20Internals/Readme.md
> License: BSD
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Abusing Windows Internals - TryHackMe writeup.

## Concept

Public write-up for Abusing Windows Internals - TryHackMe writeup.

## Objective

Reproduce the documented solution for Abusing Windows Internals - TryHackMe writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- y

## Phases

### flag_recovery: What flag is obtained after injecting the shellcode?

Perform the documented What flag is obtained after injecting the shellcode? step.

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: What flag is obtained after hollowing and injecting the shellcode?

Perform the documented What flag is obtained after hollowing and injecting the shellcode? step.

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: What flag is obtained after hijacking the thread?

Perform the documented What flag is obtained after hijacking the thread? step.

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: What flag is obtained after injecting the DLL?

Perform the documented What flag is obtained after injecting the DLL? step.

Documented artifact:
<REDACTED_FLAG>

### analysis: What protocol is used to execute asynchronously in the context of a thread?

Perform the documented What protocol is used to execute asynchronously in the context of a thread? step.

**Expected:** Asynchronous Procedure Call

### analysis: What is the Windows API call used to queue an APC function?

Perform the documented What is the Windows API call used to queue an APC function? step.

**Expected:** QueueUserAPC

### analysis: Can the void function pointer be used on a remote process? (y/n)

Perform the documented Can the void function pointer be used on a remote process? (y/n) step.

**Expected:** n

### analysis: What alternative Windows API call was used by TrickBot to create a new user thread?

Perform the documented What alternative Windows API call was used by TrickBot to create a new user thread? step.

**Expected:** RtlCreateUserThread

### exploitation: Was the injection techniques employed by TrickBot reflective? (y/n)

Perform the documented Was the injection techniques employed by TrickBot reflective? (y/n) step.

**Expected:** y

### analysis: What function name was used to manually write hooks?

Perform the documented What function name was used to manually write hooks? step.

**Expected:** write_hook_iter

## Source

- Repository: `Esther7171/TryHackMe-Walkthroughs`
- Path: `Room/Abusing Windows Internals/Readme.md`
- Commit: `138c0c2c34de41237df1170ed20b355e15193173`
- URL: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/Abusing%20Windows%20Internals/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
