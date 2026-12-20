# pysandbox

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86DB3C2F8DC73B3D`
> Repository: pwning/public-writeup
> Original path: twctf2018/pysandbox/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/pysandbox/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

We are provided with the source code to a simple Python sandbox and asked to escape it. The sandbox takes a piece of Python code as input, parses it to an AST, and walks over the AST. If it finds any banned constructs (function calls and attribute accesses) it rejects your input; otherwise, it runs the code using eval.

## Concept

We are provided with the source code to a simple Python sandbox and asked to escape it. The sandbox takes a piece of Python code as input, parses it to an AST, and walks over the AST. If it finds any banned constructs (function calls and attribute accesses) it rejects your input; otherwise, it runs the code using eval.

## Objective

Reproduce the documented solution for pysandbox and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

The AST walker is very simple - for each node, it checks if the node is allowed, and then visits a specified list of the node's attributes. Critically, it is missing some attributes for certain constructs, meaning that those attributes can contain arbitrary code that won't be visited or checked by the AST walker. Specifically, it's missing args on the Lambda construct, meaning that the arguments of a lambda function can contain arbitrary unchecked code. Arguments can have default values which ar

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/pysandbox/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/pysandbox/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
