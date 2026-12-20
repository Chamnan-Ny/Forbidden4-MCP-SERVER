# gen

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81B6DC34413A4021`
> Repository: nobodyisnobody/write-ups
> Original path: 404CTF.2022/pwn/Cache-cache/gen.c
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/404CTF.2022/pwn/Cache-cache/gen.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 404 CTF.2022
**Difficulty:** 

## Description

include  include  include  include "defs.ida.h"

## Concept

include  include  include  include "defs.ida.h"

## Objective

Use the documented gen script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- gen
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include "defs.ida.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: gen

Run the documented gen script with challenge-specific values.

```c
#include 
#include 
#include 

#include "defs.ida.h"

int rand_lim(int param_1)
{
  int iVar1;

  do {
    iVar1 = rand();
    iVar1 = iVar1 / (int)(0x7fffffff / (long)(param_1 + 1));
  } while (param_1 ?,./";
	local_128 = 4;

	bzero(msg,32);
	v4 = time(0);
	v20 = 4;
	local_130 = 0x14;
	srandom(v4);

	for (; local_130 != 0; local_130 = local_130 + -1) {
		local_12c = rand_lim((int)local_128 -1);
		local_132 = picker(local_118[local_12c]);
		strncat(msg ,&local_132,1);
	}

	puts(msg);

}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `404CTF.2022/pwn/Cache-cache/gen.c`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/404CTF.2022/pwn/Cache-cache/gen.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
