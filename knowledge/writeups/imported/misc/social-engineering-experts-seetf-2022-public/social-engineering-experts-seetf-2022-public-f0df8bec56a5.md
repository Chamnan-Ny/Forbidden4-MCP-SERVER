# Regex101 - Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D717F6A9C318F88A`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: misc/regex101/solve/solve.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/misc/regex101/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

Since we know that the correct is formed using 5 uppercase letters, 5 digits and 5 uppercase letters, we are able to easily form a RegEx to use. We should get the output of <REDACTED_FLAG>.

## Concept

Since we know that the correct is formed using 5 uppercase letters, 5 digits and 5 uppercase letters, we are able to easily form a RegEx to use. We should get the output of <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for Regex101 - Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python

## Phases

### exploitation: Solution

Since we know that the correct is formed using 5 uppercase letters, 5 digits and 5 uppercase letters, we are able to easily form a RegEx to use. We should get the output of <REDACTED_FLAG>.

Documented artifact:
<REDACTED_FLAG>\d{5}[A-Z]{6}}

**Expected:** output of <REDACTED_FLAG>.

### exploitation: Solution (command 2)

Since we know that the correct is formed using 5 uppercase letters, 5 digits and 5 uppercase letters, we are able to easily form a RegEx to use. We should get the output of <REDACTED_FLAG>.

```python
import re

matches = []

with open('flags.txt') as f:
    for line in f:
        matches += re.findall('<REDACTED_FLAG>\d{5}[A-Z]{6}}', line)

for match in matches:
    print(match)
```

**Expected:** output of <REDACTED_FLAG>.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `misc/regex101/solve/solve.md`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/misc/regex101/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
