# Baseline Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C5E2C839F4947B4`
> Repository: castiel-aj/Cybertalents-Challenges-Writeups
> Original path: Certified Threat Hunter/Challenges/BaseLine - Hunting with Powershell/Baseline-Writeup.md
> Source: https://github.com/castiel-aj/Cybertalents-Challenges-Writeups/blob/e66fc5b74cc7ea9dfa04b79f6eba928936bc1574/Certified%20Threat%20Hunter/Challenges/BaseLine%20-%20Hunting%20with%20Powershell/Baseline-Writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Baseline extract the zip file we get 2 .txt files using a command-line tool called "diff" we can get the difference between the two files and thus our answer we run this command: we get: Let's take a look at what this output means. The important thing to remember is that when diff is describing these differences to you, it's doing so in a prescriptive context: it's telling you how to change the first file to make it match the second file. The first line of the diff output contains: line numbers corresponding to the first file, a letter (a for add, c for change, or d for delete), and line numbers corresponding to the second file. culled from here it simply tells us we need to add "notepad" to the baseline file, which means that it's not there and we should add "SearchProtocolHost" to both files however on different lines. we're looking for the different process in both files. notepad is t

## Concept

Baseline extract the zip file we get 2 .txt files using a command-line tool called "diff" we can get the difference between the two files and thus our answer we run this command: we get: Let's take a look at what this output means. The important thing to remember is that when diff is describing these differences to you, it's doing so in a prescriptive context: it's telling you how to change the first file to make it match the second file. The first line of the diff output contains: line numbers corresponding to the first file, a letter (a for add, c for change, or d for delete), and line numbers corresponding to the second file. culled from here it simply tells us we need to add "notepad" to the baseline file, which means that it's not there and we should add "SearchProtocolHost" to both files however on different lines. we're looking for the different process in both files. notepad is t

## Objective

Reproduce the documented solution for Baseline Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** diff -a baseline.txt processes.txt

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
$baseline = Get-Content baseline.txt`
`$processes = Get-Content processes.txt`
`Compare-Object $baseline $processes

## Source

- Repository: `castiel-aj/Cybertalents-Challenges-Writeups`
- Path: `Certified Threat Hunter/Challenges/BaseLine - Hunting with Powershell/Baseline-Writeup.md`
- Commit: `e66fc5b74cc7ea9dfa04b79f6eba928936bc1574`
- URL: https://github.com/castiel-aj/Cybertalents-Challenges-Writeups/blob/e66fc5b74cc7ea9dfa04b79f6eba928936bc1574/Certified%20Threat%20Hunter/Challenges/BaseLine%20-%20Hunting%20with%20Powershell/Baseline-Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
