# Reverse Engineering

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4BD9D0088387CEDE`
> Repository: jesusgavancho/obsidian
> Original path: labs/mobile/mobisec/slides/reversing.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/slides/reversing.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Static Analysis: take the app, unpack it, check what's inside (don't run it). Dynamic Analysis: get to know what's going on at run-time by running the app. Dynamic Analysis Techniques 1. Debugging 2. Instrumentation

## Concept

AndroidManifest.xml Entrypoints enumeration, tell us what to expect when we run it assets/, res/ Resources, strings, binary blobs, etc. Suggestion: quickly check for weird things, but don't lose too much time classes.dex (classes2.dex, ...) disassemble / decompile them libs/\*.so: native code META-INF/\*

## Objective

Reproduce the documented solution for Reverse Engineering and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usual workflow

## Tools

strings, openssl, frida

## Phases

### analysis: Usual workflow

Key: learn when to switch between static and dynamic analysis

Documented artifact:
+-------------------------------------------+
             |                                           v
+------------+--------------+            +-----------------------------+
|                           |            |                             |
|     Static Analysis       |            |      Dynamic Analysis       |
|                           |            |                             |
+---------------------------+            +---------------+-------------+
             ^                                           |
             |                                           |
             +-------------------------------------------+

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/mobile/mobisec/slides/reversing.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/slides/reversing.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
