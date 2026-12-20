# Diffie-Hellman 2 (crypto 300)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6F4E0AE1DC6F881A`
> Repository: p4-team/ctf
> Original path: 2016-11-17-qiwi-2016/dif-hel2/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-17-qiwi-2016/dif-hel2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `diffie_hellman`
**Platform:** 2016 11 17 Qiwi 2016
**Difficulty:** 

## Description

Public 2016 11 17 qiwi 2016 write-up for Diffie-Hellman 2 (crypto 300).

## Concept

Public 2016 11 17 qiwi 2016 write-up for Diffie-Hellman 2 (crypto 300).

## Objective

Reproduce the documented solution for Diffie-Hellman 2 (crypto 300) and recover the flag.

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
p = 6703903964971298549787012499102923063739682910296196688861780721860882015036773488400937149083451713845015929093243025426876941405973284973216824503042047
ga = 842498333348457493583344221469363458551160763204392890034487820288 # g^a
gb = 89202980794122492566142873090593446023921664 # g^b
g = 9444732965739290427392

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def discrete_log(g, ga):
    for i in range(2, 1000):
        if g ** i == ga:
            return i

def main():
    p = 6703903964971298549787012499102923063739682910296196688861780721860882015036773488400937149083451713845015929093243025426876941405973284973216824503042047
    ga = 842498333348457493583344221469363458551160763204392890034487820288
    gb = 89202980794122492566142873090593446023921664
    g = 9444732965739290427392
    a = discrete_log(g, ga)
    b = discrete_log(g, gb)
    print(a)
    print(b)
    print(pow(gb, a, p))
    print(str(pow(gb, a, p))[:20])

main()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
p = 6703903964971298549787012499102923063739682910296196688861780721860882015036773488400937149083451713845015929093243025426876941405973284973216824503042047
ga = 842498333348457493583344221469363458551160763204392890034487820288 # g^a
gb = 89202980794122492566142873090593446023921664 # g^b
g = 9444732965739290427392

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def discrete_log(g, ga):
    for i in range(2, 1000):
        if g ** i == ga:
            return i

def main():
    p = 6703903964971298549787012499102923063739682910296196688861780721860882015036773488400937149083451713845015929093243025426876941405973284973216824503042047
    ga = 842498333348457493583344221469363458551160763204392890034487820288
    gb = 89202980794122492566142873090593446023921664
    g = 9444732965739290427392
    a = discrete_log(g, ga)
    b = discrete_log(g, gb)
    print(a)
    print(b)
    print(pow(gb, a, p))
    print(str(pow(gb, a, p))[:20])

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-11-17-qiwi-2016/dif-hel2/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-17-qiwi-2016/dif-hel2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
