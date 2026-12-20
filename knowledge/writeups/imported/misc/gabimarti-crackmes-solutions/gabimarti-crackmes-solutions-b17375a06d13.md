# oguzbey Lucky Numbers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37DBBF8915A94DBC`
> Repository: gabimarti/crackmes-solutions
> Original path: crackmes.one/oguzbey-Lucky_Numbers/b1h0-oguzbey-Lucky_Numbers.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/crackmes.one/oguzbey-Lucky_Numbers/b1h0-oguzbey-Lucky_Numbers.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download lucky_numbers from this link. We have here an executable in ELF format (Linux). Shows us only the message "Lucky Numbers" and expects us to enter, apparently a number. But something very curious happens. If the number has more than two digits, the remaining digits are tried to be executed in console after the program ends. So we already have a first clue, and that is that the number has to be a value between 0 and 99. And we have a side effect that could lead to the execution of a command. Take note of the following screenshot. Let's do the static analysis ...

## Concept

We start by analyzing the data section and find the following texts. Assigning labels for better identification. Here we have the code part where the success or error messages are shown, where it is verified that it makes calls to the Linux Syscalls. You can find a reference to these calls at the following link: https://syscalls.kernelgrok.com/ Next, we have the main function, which begins at the entry point, and is the one that we have to analyze more deeply to understand how the number entered by the user is verified. After entering the numerical value, which we already know must be 2 digits, it makes the corresponding conversion of each digit to its numerical value subtracting the ASCII v

## Objective

Reproduce the documented solution for oguzbey Lucky Numbers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra's static analysis

## Tools

ghidra

## Phases

### analysis: Ghidra's static analysis

We start by analyzing the data section and find the following texts. Assigning labels for better identification. Here we have the code part where the success or error messages are shown, where it is verified that it makes calls to the Linux Syscalls. You can find a reference to these calls at the following link: https://syscalls.kernelgrok.com/ Next, we have the main function, which begins at the entry point, and is the one that we have to analyze more deeply to understand how the number entered

**Expected:** shown, where it is verified that it makes calls to the Linux Syscalls.

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `crackmes.one/oguzbey-Lucky_Numbers/b1h0-oguzbey-Lucky_Numbers.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/crackmes.one/oguzbey-Lucky_Numbers/b1h0-oguzbey-Lucky_Numbers.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
