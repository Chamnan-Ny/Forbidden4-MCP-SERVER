# Google CTF 2023 - RE: Zermatt writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49EE5AAEDC1BEB04`
> Repository: google/google-ctf
> Original path: 2023/quals/rev-zermatt/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/rev-zermatt/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2023
**Difficulty:** 

## Description

Public 2023 write-up for Google CTF 2023 - RE: Zermatt writeup.

## Concept

Public 2023 write-up for Google CTF 2023 - RE: Zermatt writeup.

## Objective

Reproduce the documented solution for Google CTF 2023 - RE: Zermatt writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
$ lua code.lua 
 _____             _     ___ _____ ____ 
|   __|___ ___ ___| |___|   |_   _|  __|
|  |  | . | . | . | | -_| - asd
LOSE

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
local v8=_G[v7("\79\15\131\30\40\13\20\203","\59\96\237\107\69\111\113\185")]

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
local v8=_G["tonumber"]

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
local v124=0
                           while true do
                              if (v124==1) then
                                 v66=1
                                 break
                              end
                              if (v124==0) then
                                 v67=v62[998 -((2556 -1641) + 82) ]
                                 v68=v62[287 -(134 + 151) ]
                                 v124=1
                              end
                           end

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
v67=v62[998 -((2556 -1641) + 82) ]
                                 v68=v62[287 -(134 + 151) ]
                                 v66=1

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
v67=v62[1]
                                 v68=v62[2]
                                 v66=1

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/rev-zermatt/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/rev-zermatt/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
