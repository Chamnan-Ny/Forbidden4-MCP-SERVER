# The Star

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3702BA59C6EB9211`
> Repository: JawadPy/BlackHat-2023-SA
> Original path: The Star/solution/README.md
> Source: https://github.com/JawadPy/BlackHat-2023-SA/blob/5555f4170e05d085347087ee860a26273d07e08b/The%20Star/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** BlackHat 2023 SA
**Difficulty:** 

## Description

First, I want you to read: https://pillow.readthedocs.io/en/stable/releasenotes/9.0.0.html#restrict-builtins-available-to-imagemath-eval This can give you a clear idea about what's going on here. You have only one hint: 8388065495809286503 can be converted to hex, and then you can convert it to text. You will find that the result is the flag (integer > hex > text), which means your flag is in the expression variable. By this information, you may run Image Generator.exe and enter the following inputs: 1 1 print( ) Then you will have your flag on the screen, but why? In PIL library before version 9.0.0, it allowed you to perform Python code inside the ImageMath.eval(). So, you may print that v

## Concept

First, I want you to read: https://pillow.readthedocs.io/en/stable/releasenotes/9.0.0.html#restrict-builtins-available-to-imagemath-eval This can give you a clear idea about what's going on here. You have only one hint: 8388065495809286503 can be converted to hex, and then you can convert it to text. You will find that the result is the flag (integer > hex > text), which means your flag is in the expression variable. By this information, you may run Image Generator.exe and enter the following inputs: 1 1 print( ) Then you will have your flag on the screen, but why? In PIL library before version 9.0.0, it allowed you to perform Python code inside the ImageMath.eval(). So, you may print that v

## Objective

Reproduce the documented solution for The Star and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

First, I want you to read: https://pillow.readthedocs.io/en/stable/releasenotes/9.0.0.html#restrict-builtins-available-to-imagemath-eval This can give you a clear idea about what's going on here. You have only one hint: 8388065495809286503 can be converted to hex, and then you can convert it to text. You will find that the result is the flag (integer > hex > text), which means your flag is in the expression variable. By this information, you may run Image Generator.exe and enter the following in

**Expected:** the result is the flag (integer > hex > text), which means your flag is in the expression variable.

## Source

- Repository: `JawadPy/BlackHat-2023-SA`
- Path: `The Star/solution/README.md`
- Commit: `5555f4170e05d085347087ee860a26273d07e08b`
- URL: https://github.com/JawadPy/BlackHat-2023-SA/blob/5555f4170e05d085347087ee860a26273d07e08b/The%20Star/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
