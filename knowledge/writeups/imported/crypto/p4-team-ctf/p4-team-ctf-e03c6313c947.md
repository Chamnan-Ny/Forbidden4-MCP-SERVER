# Diffie-Hellman 1 (crypto 300)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-499CBB0F74962586`
> Repository: p4-team/ctf
> Original path: 2016-11-17-qiwi-2016/dif-hel/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-17-qiwi-2016/dif-hel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `diffie_hellman`
**Platform:** 2016 11 17 Qiwi 2016
**Difficulty:** 

## Description

Public 2016 11 17 qiwi 2016 write-up for Diffie-Hellman 1 (crypto 300).

## Concept

Public 2016 11 17 qiwi 2016 write-up for Diffie-Hellman 1 (crypto 300).

## Objective

Reproduce the documented solution for Diffie-Hellman 1 (crypto 300) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
p = 8986158661930085086019708402870402191114171745913160469454315876556947370642799226714405016920875594030192024506376929926694545081888689821796050434591251
g = 6
gc =  5361617800833598741530924081762225477418277010142022622731688158297759621329407070985497917078988781448889947074350694220209769840915705739528359582454617 # g^c mod p
a = 230
b = 250

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
secret = <REDACTED_SECRET>, a, p), b, p)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
p = 8986158661930085086019708402870402191114171745913160469454315876556947370642799226714405016920875594030192024506376929926694545081888689821796050434591251
g = 6
gc =  5361617800833598741530924081762225477418277010142022622731688158297759621329407070985497917078988781448889947074350694220209769840915705739528359582454617 # g^c mod p
a = 230
b = 250

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
secret = <REDACTED_SECRET>, a, p), b, p)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-11-17-qiwi-2016/dif-hel/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-17-qiwi-2016/dif-hel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
