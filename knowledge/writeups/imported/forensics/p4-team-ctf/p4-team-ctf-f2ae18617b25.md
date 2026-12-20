# Ocean of sockets (forensics, 200p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E46068308ADFAAF3`
> Repository: p4-team/ctf
> Original path: 2018-09-15-trendmicro/for_ocean/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-09-15-trendmicro/for_ocean/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2018 09 15 Trendmicro
**Difficulty:** 

## Description

Public 2018 09 15 trendmicro write-up for Ocean of sockets (forensics, 200p).

## Concept

Public 2018 09 15 trendmicro write-up for Ocean of sockets (forensics, 200p).

## Objective

Reproduce the documented solution for Ocean of sockets (forensics, 200p) and recover the flag.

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
s = '%|r%uL5bbA0F?5bC0E9b0_4b2?N'
    for c in zip(s, "<REDACTED_FLAG>"):
        print(ord(c[0]) - ord(c[1]))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
for character in cookie:
        number = ord(character)
        if number - 47 < ord(' '):
            number += 47
        else:
            number -= 47
        result += chr(number)
    print(result)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-09-15-trendmicro/for_ocean/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-09-15-trendmicro/for_ocean/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
