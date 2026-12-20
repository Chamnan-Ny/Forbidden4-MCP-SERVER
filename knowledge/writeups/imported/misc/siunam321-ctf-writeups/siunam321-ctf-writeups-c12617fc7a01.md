# ST Code (I)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8C22F60FF7CD1E04`
> Repository: siunam321/CTF-Writeups
> Original path: HKCERT-CTF-2023/misc/ST-Code-I/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2023/misc/ST-Code-I/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HKCERT CTF 2023
**Difficulty:** 

## Description

198 solves / 50 points Author: ozetta Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

198 solves / 50 points Author: ozetta Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for ST Code (I) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the Flag

## Tools

wget, file

## Phases

### flag_recovery: Find the Flag

In this challenge, we can go the web application at http://stcode-3983gi.hkcert23.pwnable.hk:28211: In here, we can see that there're 3 routes (endpoints): /flag, /flag2, and /source. Let's go to /flag first: In here, there's a QR code. However, it looks a bit odd? Like some of those squares are rounded. Let's view the source page and take a look at what is it: Oh! It's an SVG (Scalable Vector Graphics) image! Hmm?? Wait a minute, why there're some random rx attribute? According to mdn web docs,

```bash
┌[siunam♥Mercury]-(~/ctf/HKCERT-CTF-2023/misc/ST-Code-(I))-[2023.11.12|20:37:55(HKT)]
└> cat flag1.svg | grep "<rect rx=" | cut -d"=" -f2 | cut -d'"' -f2 | tr -d "\n" | perl -lpe '$_=pack"B*",$_'
<REDACTED_FLAG>
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/HKCERT-CTF-2023/misc/ST-Code-(I))-[2023.11.12|20:30:23(HKT)]
└> wget http://stcode-3983gi.hkcert23.pwnable.hk:28211/flag1 -O flag1.svg
[...]
...
┌[siunam♥Mercury]-(~/ctf/HKCERT-CTF-2023/misc/ST-Code-(I))-[2023.11.12|20:31:59(HKT)]
└> cat flag1.svg | grep "
  
  
[...]
...
┌[siunam♥Mercury]-(~/ctf/HKCERT-CTF-2023/misc/ST-Code-(I))-[2023.11.12|20:33:07(HKT)]
└> cat flag1.svg | grep " cat flag1.svg | grep "<rect rx=" | cut -d"=" -f2
"0" x
"1" x
"1" x
"0" x
[...]
...
┌[siunam♥Mercury]-(~/ctf/HKCERT-CTF-2023/misc/ST-Code-(I))-[2

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HKCERT-CTF-2023/misc/ST-Code-I/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2023/misc/ST-Code-I/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
