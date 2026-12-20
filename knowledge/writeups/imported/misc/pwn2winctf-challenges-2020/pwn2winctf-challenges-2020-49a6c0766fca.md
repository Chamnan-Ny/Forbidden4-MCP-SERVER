# get flag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8F8E6BF16CD0590`
> Repository: pwn2winctf/challenges-2020
> Original path: web-Dr Manhattan/deploy/get_flag.c
> Source: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/web-Dr%20Manhattan/deploy/get_flag.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2020
**Difficulty:** 

## Description

include  include  include  define _GNU_SOURCE

## Concept

include  include  include  define _GNU_SOURCE

## Objective

Use the documented get flag script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- get flag
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  define _GNU_SOURCE

**Expected:** The script's inputs and assumptions match the target.

### exploitation: get flag

Run the documented get flag script with challenge-specific values.

```c
#include 
#include 
#include 
#define _GNU_SOURCE

int main() {
	FILE *fptr ;
	char flag[100];

	gid_t gid = getegid();
	setresgid(gid, gid, gid);

	fptr = fopen("/flag.txt","r");
	fscanf(fptr,"%s",flag);
	printf("%s\n",flag);
	fclose(fptr);

	return 0; 
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `pwn2winctf/challenges-2020`
- Path: `web-Dr Manhattan/deploy/get_flag.c`
- Commit: `7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c`
- URL: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/web-Dr%20Manhattan/deploy/get_flag.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
