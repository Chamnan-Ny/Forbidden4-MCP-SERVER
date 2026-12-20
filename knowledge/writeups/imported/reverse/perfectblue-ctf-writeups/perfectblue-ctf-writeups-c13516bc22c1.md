# Gibberish

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5A060EC207F9AD37`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/csaw-ctf-2019-quals/gibberish-200/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/csaw-ctf-2019-quals/gibberish-200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** 2019
**Difficulty:** 

## Description

Public 2019 write-up for Gibberish.

## Concept

Reproduce the documented solution for Gibberish and recover the flag.

## Objective

Reproduce the documented solution for Gibberish and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

netcat, python, strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
"dqzkenxmpsdoe_qkihmd",
"jffglzbo_zghqpnqqfjs",
"kdwx_vl_rnesamuxugap",
"ozntzohegxagreedxukr",
"xujaowgbjjhydjmmtapo",
"pwbzgymqvpmznoanomzx",
"qaqhrjofhfiuyt_okwxn",
"a_anqkczwbydtdwwbjwi",
"zoljafyuxinnvkxsskdu",
"irdlddjjokwtpbrrr_yj",
"cecckcvaltzejskg_qrc",
"vlpwstrhtcpxxnbbcbhv",
"spirysagnyujbqfhldsk",
"bcyqbikpuhlwordznpth",
"_xkiiusddvvicipuzyna",
"wsxyupdsqatrkzgawzbt",
"ybg_wmftbdcvlhhidril",
"ryvmngilaqkbsyojgify",
"mvefjqtxzmxf_vcyhelf",
"hjhofxwrk_rpwli_mxv_",
"enupmannieqqzcyevs_w",
"uhmvvb_cfgjkggjpavub",
"gktdphqiswomuwzvjtog",
"lgoehepwclbaifvtfoeq",
"nm_uxrukmof_fxsfpcqz",
"ttsbclzyyuslmutcylcm",

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
nc rev.chal.csaw.io 1000
Find the Key!
first_ever_challenge
Correct!
<REDACTED_FLAG>
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/csaw-ctf-2019-quals/gibberish-200/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/csaw-ctf-2019-quals/gibberish-200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
