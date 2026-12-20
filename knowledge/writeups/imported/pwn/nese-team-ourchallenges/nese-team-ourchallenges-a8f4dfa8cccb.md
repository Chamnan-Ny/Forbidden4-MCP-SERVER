# cqueues

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-907D640A0E75F90E`
> Repository: NeSE-Team/OurChallenges
> Original path: XNUCA2019Qualifier/Pwn/ls/cqueues/README.md
> Source: https://github.com/NeSE-Team/OurChallenges/blob/c7c2c3b5e377fc9f9c9ac5dfefa72630d6b4307f/XNUCA2019Qualifier/Pwn/ls/cqueues/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** XNUCA 2019 Qualifier
**Difficulty:** 

## Description

There is no separate ./configure step at the moment. System introspection occurs during compile time. However, the configure Make target can be used to cache the build environment.

## Concept

There is no separate ./configure step at the moment. System introspection occurs during compile time. However, the configure Make target can be used to cache the build environment.

## Objective

Reproduce the documented solution for cqueues and recover the flag.

## Prerequisites

- Invoking the configure target will cache the Make environment and reload the variable values on subsequent invocations. Variables can be modified on an individual basis after this.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Lua APIs
- Toolchain Flags

## Phases

### analysis: Lua APIs

cqueues targets the three latest Lua APIs---5.1, 5.2, and 5.3---and all can be compiled simultaneously. Supported build targets are automatically detected by default. To override API autodetection specify LUA_APIS. For example,

```bash
make LUA_APIS="5.2 5.3"
```

### flag_recovery: Toolchain Flags

All the common GNU-style compiler variables are supported, including CC, CPPFLAGS, CFLAGS, LDFLAGS, SOFLAGS, and LIBS. Note that you can specify the path to both Lua 5.1, 5.2, and 5.3 include headers at the same time in CPPFLAGS; the build system will work things out to ensure the correct headers are loaded at compile-time. To specify them explicitly provide LUA51_CPPFLAGS - preprocessor flags for Lua 5.1 LUA52_CPPFLAGS - preprocessor flags for Lua 5.2 LUA53_CPPFLAGS - preprocessor flags for Lua

**Expected:** $ $(CC) $(ALL_LUA53_CPPFLAGS) $(ALL_CPPFLAGS)

## Source

- Repository: `NeSE-Team/OurChallenges`
- Path: `XNUCA2019Qualifier/Pwn/ls/cqueues/README.md`
- Commit: `c7c2c3b5e377fc9f9c9ac5dfefa72630d6b4307f`
- URL: https://github.com/NeSE-Team/OurChallenges/blob/c7c2c3b5e377fc9f9c9ac5dfefa72630d6b4307f/XNUCA2019Qualifier/Pwn/ls/cqueues/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
