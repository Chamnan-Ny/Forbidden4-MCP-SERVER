# CompileMe

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4C0A713CBA9B11C0`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/re/compile-me/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/re/compile-me/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

Sourceless binaries are so last gen. Here's a binaryless source, but beware: compiling the code might take longer than you are willing to wait.

## Concept

Sourceless binaries are so last gen. Here's a binaryless source, but beware: compiling the code might take longer than you are willing to wait.

## Objective

Reproduce the documented solution for CompileMe and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

This is a thinly veiled sudoku. The original grid is which we can actually find online and has the unique solution which we can convert back to the .NET types. Now the key is just the concatenations of all the typeof(T).Name, so we can solve this with a C# script:

Documented artifact:
var types = new[] { typeof(bool), typeof(byte), typeof(sbyte), typeof(short), typeof(ushort), typeof(int), typeof(uint), typeof(long), typeof(ulong) };
var key = string.Concat("812753649943682175675491283154237896369845721287169534521974368438526917796318452".Select(i => types[i - '1'].Name));
var enc = Convert.FromBase64String("To8nQU1OWzL4qzlMYUPPeCI68VIueVeBrtZYuNkHv5TfVXoriYjNIW23S0DHdPNQW84enVObbXmPF6O1xs1+9MiWVAu6T39L");
Console.WriteLine(string.Concat(new System.Security.Cryptography.Rfc2898DeriveBytes(key, 0).GetBytes(99).Zip(enc, (a, b) => (char)(a ^ b))));

**Expected:** 800000000003600000070090200050007000000045700000100030001000068008500010090000400
...
812753649943682175675491283154237896369845721287169534521974368438526917796318452

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/re/compile-me/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/re/compile-me/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
