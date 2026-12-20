# SMTPresident (crypto 400)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DB033551B063E8E`
> Repository: p4-team/ctf
> Original path: 2016-11-05-hack-the-vote/smtp_crypto_400/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-05-hack-the-vote/smtp_crypto_400/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2016 11 05 Hack The Vote
**Difficulty:** 

## Description

Public 2016 11 05 hack the vote write-up for SMTPresident (crypto 400).

## Concept

Public 2016 11 05 hack the vote write-up for SMTPresident (crypto 400).

## Objective

Reproduce the documented solution for SMTPresident (crypto 400) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, gmpy2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def solve_crt(residues, moduluses):
    import gmpy2
    N = reduce(lambda x, y: x * y, moduluses)
    Nxs = [N / n for n in moduluses]
    ds = [gmpy2.invert(N / n, n) for n in moduluses]
    mults = [residues[i] * Nxs[i] * ds[i] for i in range(len(moduluses))]
    return reduce(lambda x, y: x + y, mults) % N
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
4/5/16
Sub##ct:#My ##llow#D#C#Mem###s
#onte#t:##e#p t#####a## 18#2#661##4##08#4##47#2#1#1##1#5#6#0#9#90###6467#24##1180###8#2#29##8705350##6#####6#13#0#7###553# t##t'# ##e key #e a#ree####.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Subject: My Fellow DNC Members
Content: Keep this safe 1862866103431083493477241717117566609979097064670248011800478128293487053500169824960133057115553, that's the key we agreed on.

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def solve_crt(residues, moduluses):
    import gmpy2
    N = reduce(lambda x, y: x * y, moduluses)
    Nxs = [N / n for n in moduluses]
    ds = [gmpy2.invert(N / n, n) for n in moduluses]
    mults = [residues[i] * Nxs[i] * ds[i] for i in range(len(moduluses))]
    return reduce(lambda x, y: x + y, mults) % N
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
4/5/16
Sub##ct:#My ##llow#D#C#Mem###s
#onte#t:##e#p t#####a## 18#2#661##4##08#4##47#2#1#1##1#5#6#0#9#90###6467#24##1180###8#2#29##8705350##6#####6#13#0#7###553# t##t'# ##e key #e a#ree####.

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
Subject: My Fellow DNC Members
Content: Keep this safe 1862866103431083493477241717117566609979097064670248011800478128293487053500169824960133057115553, that's the key we agreed on.

## Source

- Repository: `p4-team/ctf`
- Path: `2016-11-05-hack-the-vote/smtp_crypto_400/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-05-hack-the-vote/smtp_crypto_400/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
