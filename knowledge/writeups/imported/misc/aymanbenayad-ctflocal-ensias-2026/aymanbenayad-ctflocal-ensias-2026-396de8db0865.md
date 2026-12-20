# base248

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ADB2E5869E410742`
> Repository: aymanbenayad/CTFLocal-ENSIAS-2026
> Original path: misc/base2_48/solve/README.md
> Source: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/misc/base2_48/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTFLocal ENSIAS 2026
**Difficulty:** 

## Description

Description: "I've created a new encoding method! Behold Base 2^48." The file coded.txt was provided with the content: "Vm0weE5GVXhTWGhYYmtwT1ZtMVNXVmxVU2xOV1ZteHlWMjVrVjJKSGVGbFVWbHBQWVcxS1IxZHVhRlpOYWtZeldWUkJlRmRXUm5KYVJuQlhWbXhWZUZZeFdtdFRNVnAwVkd0c2FGSnNjRmhVVkVKTFVsWmFjVkpzV214U01VcElXVEJXVjFaWFNsWlhiRkpXWWtad1YxcFZXbXRXVmtaMFpFWmFUbFpYZDNwV1JFWmhWakZhV0ZOc2FHeFNWR3hXVm14a2IxSkdVbk5YYlVaVVVqRmFTRmt3VlRWV01ERlhZMFpvVjFKc2NHaFpha1p6VmpGT2NWZHRiRlJTV0VKWVZrWldZVk14UlhoVldHaFRWa2Q0VWxaV1VYZFBVVDA5"

## Concept

Description: "I've created a new encoding method! Behold Base 2^48." The file coded.txt was provided with the content: "Vm0weE5GVXhTWGhYYmtwT1ZtMVNXVmxVU2xOV1ZteHlWMjVrVjJKSGVGbFVWbHBQWVcxS1IxZHVhRlpOYWtZeldWUkJlRmRXUm5KYVJuQlhWbXhWZUZZeFdtdFRNVnAwVkd0c2FGSnNjRmhVVkVKTFVsWmFjVkpzV214U01VcElXVEJXVjFaWFNsWlhiRkpXWWtad1YxcFZXbXRXVmtaMFpFWmFUbFpYZDNwV1JFWmhWakZhV0ZOc2FHeFNWR3hXVm14a2IxSkdVbk5YYlVaVVVqRmFTRmt3VlRWV01ERlhZMFpvVjFKc2NHaFpha1p6VmpGT2NWZHRiRlJTV0VKWVZrWldZVk14UlhoVldHaFRWa2Q0VWxaV1VYZFBVVDA5"

## Objective

Reproduce the documented solution for base248 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

file, cyberchef

## Phases

### analysis: Writeup

To understand base 2^48, I first have to understand the known encoder Base64. It works by grouping binary data into 24-bit blocks, splitting them into four 6-bit values, and mapping each value to one character from a 64-character alphabet (A–Z, a–z, 0–9, +, /). By this definition, a base 2^48 encoding would group binary data into 48-bit blocks, with each block represented by a single symbol from an alphabet of size 2^48, which is not feasible. When we look at the content of coded.txt, it appears

## Source

- Repository: `aymanbenayad/CTFLocal-ENSIAS-2026`
- Path: `misc/base2_48/solve/README.md`
- Commit: `6ae0d27a4648397d2b4784a3ac4eb8da999f9e35`
- URL: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/misc/base2_48/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
