# getflag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44023EC3BC81FB1E`
> Repository: nobodyisnobody/write-ups
> Original path: FCSC.2023/pwn/http2/getflag.c
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/FCSC.2023/pwn/http2/getflag.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** FCSC.2023
**Difficulty:** 

## Description

include  include  define FLAG "./flag.txt"

## Concept

include  include  define FLAG "./flag.txt"

## Objective

Use the documented getflag script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- getflag
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

include  include  define FLAG "./flag.txt"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: getflag

Run the documented getflag script with challenge-specific values.

```c
#include 
#include 

#define FLAG "./flag.txt"

int main(void)
{
	char flag[0x100];

	FILE *fp = fopen(FLAG, "r");
	if(NULL == fp) {
		perror("fopen");
		return EXIT_FAILURE;
	}

	if(NULL == fgets(flag, sizeof(flag), fp)) {
		perror("fgets");
		return EXIT_FAILURE;
	}

	fclose(fp);
	puts(flag);

	return EXIT_SUCCESS;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `FCSC.2023/pwn/http2/getflag.c`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/FCSC.2023/pwn/http2/getflag.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
