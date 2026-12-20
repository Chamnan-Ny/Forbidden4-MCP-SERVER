# Spies (DNS, 466p, 21 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A740F4B17A348E28`
> Repository: p4-team/ctf
> Original path: 2017-09-17-ekoparty/spies_dns/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-17-ekoparty/spies_dns/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** 2017 09 17 Ekoparty
**Difficulty:** 

## Description

Public 2017 09 17 ekoparty write-up for Spies (DNS, 466p, 21 solved).

## Concept

Public 2017 09 17 ekoparty write-up for Spies (DNS, 466p, 21 solved).

## Objective

Reproduce the documented solution for Spies (DNS, 466p, 21 solved) and recover the flag.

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

Documented artifact:
Watch out from those prying eyes! 
It seems someone is opening everything to the world, find that webcam and you will see for yourself!

https://mydns.webcam/

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
for host in host_list:
        if host != "crazy.mydns.webcam":
            try:
                result = requests.get("http://" + host, timeout=1)
                if "billing" not in result.text:
                    print(host, result.text)
            except:
                pass
    pass
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-09-17-ekoparty/spies_dns/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-17-ekoparty/spies_dns/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
