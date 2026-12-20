# Lisp.js

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E49CA7071862D3E6`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2023/Lisp.js/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/Lisp.js/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HITCON CTF 2023
**Difficulty:** 

## Description

A brand new Lisp interpreter implemented in JavaScript!

## Concept

A brand new Lisp interpreter implemented in JavaScript!

## Objective

Reproduce the documented solution for Lisp.js and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat

## Phases

### exploitation: Solution

Since you can do arbitrary attribute access, it is possible to climb the function call stack from any function using .caller, and you will eventually reach the CJS wrapper function: function(exports, require, module, filename, dirname) { ... } From there, you can find the exported function of runtime.js from require.cache, and extendedScope have j2l and l2j functions that can help you call arbitrary JS functions from Lisp. So now you can call require('child_process').execSync to execute ./readfl

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2023/Lisp.js/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/Lisp.js/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
