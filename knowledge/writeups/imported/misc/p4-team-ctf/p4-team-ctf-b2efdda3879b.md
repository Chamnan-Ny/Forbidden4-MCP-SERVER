# COBOL (RE, 485p, 10 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6C404A5B7966CFD3`
> Repository: p4-team/ctf
> Original path: 2017-09-17-ekoparty/cobol_re/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-17-ekoparty/cobol_re/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017 09 17 Ekoparty
**Difficulty:** 

## Description

Public 2017 09 17 ekoparty write-up for COBOL (RE, 485p, 10 solved).

## Concept

Public 2017 09 17 ekoparty write-up for COBOL (RE, 485p, 10 solved).

## Objective

Reproduce the documented solution for COBOL (RE, 485p, 10 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import codecs
import ebcdic

def decode():
    with codecs.open("EKO.SAVF", 'rb') as input_file:
        print(input_file.read().decode('cp1148'))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
YOU ARE RIGHTWE}m_A4rREg0_RrpUN+0NI04NGsa_O+7UT3313F_+rGO3hODt0_In4DE{OASKE  NOPE], YOUR SECRET IS WRONG]

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
}m_A4rREg0_RrpUN+0NI04NGsa_O+7UT3313F_+rGO3hODt0_In4DE{OASKE

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
WE_ARE_RUNNING_OUT13+r3ht0n4{OKE

## Source

- Repository: `p4-team/ctf`
- Path: `2017-09-17-ekoparty/cobol_re/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-17-ekoparty/cobol_re/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
