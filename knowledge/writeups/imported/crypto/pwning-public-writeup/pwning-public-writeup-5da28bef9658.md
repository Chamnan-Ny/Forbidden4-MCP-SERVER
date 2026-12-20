# Lost Key Again

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD0F6BE433291D20`
> Repository: pwning/public-writeup
> Original path: hitcon2019/lost_key_again/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2019/lost_key_again/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Hitcon 2019
**Difficulty:** 

## Description

Public hitcon 2019 write-up for Lost Key Again.

## Concept

Public hitcon 2019 write-up for Lost Key Again.

## Objective

Reproduce the documented solution for Lost Key Again and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
oracle(x+"\x00")
= ("X: "+x+"\x00")^e mod n
= (("X: "+x)*256)^e mod n
= ("X: "+x)^e(256^e) mod n
= oracle(x)(256^e) mod n

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
oracle(x+"\x00\x00")oracle(x) - oracle(x+"\x00")^2 = 0 mod n

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
python -m primefac -m=p+1 28152737628466294873353447700677616804377761540447615032304834412268931104665382061141878570495440888771518997616518312198719994551237036466480942443879131169765243306374805214525362072592889691405243268672638788064054189918713974963485194898322382615752287071631796323864338560758158133372985410715951157
```

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2019/lost_key_again/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2019/lost_key_again/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
