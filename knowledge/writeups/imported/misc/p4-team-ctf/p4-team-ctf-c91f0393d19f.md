# Fibonacci (ppc 400)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEC11829D96CDAF5`
> Repository: p4-team/ctf
> Original path: 2016-12-17-3dsctf/ppc_400_fibonacci/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-17-3dsctf/ppc_400_fibonacci/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 12 17 3 Dsctf
**Difficulty:** 

## Description

Public 2016 12 17 3 dsctf write-up for Fibonacci (ppc 400).

## Concept

Public 2016 12 17 3 dsctf write-up for Fibonacci (ppc 400).

## Objective

Reproduce the documented solution for Fibonacci (ppc 400) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
calls = [0, 0] + [0] * (n + 1)
for i in range(2, n + 1):
	calls[i] = calls[i - 1] + calls[i - 2] + 2
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
calls = [0, 0] + [0] * (n + 1)
for i in range(2, n + 1):
	calls[i] = calls[i - 1] + calls[i - 2] + 2
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-12-17-3dsctf/ppc_400_fibonacci/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-17-3dsctf/ppc_400_fibonacci/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
