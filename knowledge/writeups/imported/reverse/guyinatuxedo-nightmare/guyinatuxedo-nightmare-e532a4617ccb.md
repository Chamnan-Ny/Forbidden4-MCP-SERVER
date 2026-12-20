# Intro

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-314EB283FC159446`
> Repository: guyinatuxedo/nightmare
> Original path: modules/00-intro/readme.md
> Source: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/00-intro/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The reason why I went with CTF challenges for teaching binary exploitation / reverse engineering, is because most challenges only contain a small subset of exploitation knowledge. With this format I can split it up into different subjects like buffer overflow into calling shellcode and fast bin exploitation, so it can be covered like a somewhat normal course.

## Concept

The reason why I went with CTF challenges for teaching binary exploitation / reverse engineering, is because most challenges only contain a small subset of exploitation knowledge. With this format I can split it up into different subjects like buffer overflow into calling shellcode and fast bin exploitation, so it can be covered like a somewhat normal course.

## Objective

Most of the time, your objective is to obtain code execution on a box and pop a root shell. If you have a different objective, it will usually be stated on the top line of the writeup. In almost every instance where your objective isn't to pop a shell, it's to get a CTF flag associated with this challenge, from the binary.

## Prerequisites

- For your environment to actually do this work, I would recommend having an Ubuntu VM. However don't let me tell you how to live your life.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Binary Exploitation

## Tools

pwntools, gdb, file, ghidra

## Phases

### exploitation: Binary Exploitation

First off what's a binary? A binary is compiled code. When a programmer writes code in a language like C, the C code isn't what gets actually ran. It is compiled into a binary file and the binary is run. Binary exploitation is the process of actually exploiting a binary, but what does that mean? In a lot of code, you will find bugs. Think of a bug as a mistake in code that will allow for unintended functionality. As an attacker we can leverage this bug to attack the binary, and actually force it

## Source

- Repository: `guyinatuxedo/nightmare`
- Path: `modules/00-intro/readme.md`
- Commit: `c1d643aeade6893944fea413694dbd46f56fa197`
- URL: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/00-intro/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
