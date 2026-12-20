# RrEeGgEeXx (re 75)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6C751053E7C222B4`
> Repository: p4-team/ctf
> Original path: 2016-10-26-ekoparty/re_75/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-10-26-ekoparty/re_75/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2016 10 26 Ekoparty
**Difficulty:** 

## Description

Public 2016 10 26 ekoparty write-up for RrEeGgEeXx (re 75).

## Concept

Public 2016 10 26 ekoparty write-up for RrEeGgEeXx (re 75).

## Objective

Reproduce the documented solution for RrEeGgEeXx (re 75) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Program.check_regex("^.{40}$", input) 
&& Program.check_regex("\\w{3}\\{.*\\}", input) 
&& Program.check_regex("_s.*e_", input) 
&& Program.check_regex("\\{o{2}O{2}o{2}", input) 
&& Program.check_regex("O{2}o{2}O{2}\\}", input) 
&& Program.check_regex("sup3r_r3g3x_challenge", input)

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Program.check_regex("^.{40}$", input) 
&& Program.check_regex("\\w{3}\\{.*\\}", input) 
&& Program.check_regex("_s.*e_", input) 
&& Program.check_regex("\\{o{2}O{2}o{2}", input) 
&& Program.check_regex("O{2}o{2}O{2}\\}", input) 
&& Program.check_regex("sup3r_r3g3x_challenge", input)

## Source

- Repository: `p4-team/ctf`
- Path: `2016-10-26-ekoparty/re_75/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-10-26-ekoparty/re_75/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
