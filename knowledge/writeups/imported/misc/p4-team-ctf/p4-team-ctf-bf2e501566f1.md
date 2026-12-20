# Adversarial (Misc/PPC)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8C234F8271FDE2DF`
> Repository: p4-team/ctf
> Original path: 2017-11-09-defcamp-final/adversarial/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-11-09-defcamp-final/adversarial/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017 11 09 Defcamp Final
**Difficulty:** 

## Description

Public 2017 11 09 defcamp final write-up for Adversarial (Misc/PPC).

## Concept

Public 2017 11 09 defcamp final write-up for Adversarial (Misc/PPC).

## Objective

Reproduce the documented solution for Adversarial (Misc/PPC) and recover the flag.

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
def get_probability(z):
	return 1./(1+np.exp(-(z)))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def solve(feats):
    return [-1 if feats[i] < 0 else 1 for i in range(len(feats))]
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-11-09-defcamp-final/adversarial/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-11-09-defcamp-final/adversarial/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
