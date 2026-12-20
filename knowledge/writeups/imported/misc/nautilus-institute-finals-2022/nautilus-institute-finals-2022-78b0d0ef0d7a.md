# NautilusRand

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-392D901917A55EF9`
> Repository: Nautilus-Institute/finals-2022
> Original path: NautilusRand/NautilusRand.c
> Source: https://github.com/Nautilus-Institute/finals-2022/blob/105a488841f4a22d3eef023622a3e2521923569d/NautilusRand/NautilusRand.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Finals 2022
**Difficulty:** 

## Description

include "sha512.h" include "WELL512a.h" include "NautilusRand.h" include  include  include  include  include  include  include  include  ifdef __cplusplus endif

## Concept

include "sha512.h" include "WELL512a.h" include "NautilusRand.h" include  include  include  include  include  include  include  include  ifdef __cplusplus endif

## Objective

Use the documented NautilusRand script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- NautilusRand
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include "sha512.h" include "WELL512a.h" include "NautilusRand.h" include  include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: NautilusRand

Run the documented NautilusRand script with challenge-specific values.

```c
#include "sha512.h"
#include "WELL512a.h"
#include "NautilusRand.h"

#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

void NautilusInitRandFile(char *Filename)
{
	int fd;
	off_t FileSize;
	uint8_t *Data;

	//open up the file and process it into the rand data function
	fd = open(Filename, O_RDONLY);
	if(fd = 4) {
			*(uint32_t *)&Buffer[CurPos] = (uint32_t)CurValue;
			CurValue >>= 32;
			Len -= 4;
			CurPos += 4;
		}
		if(Len >= 2) {
			*(uint16_t *)&Buffer[CurPos] = (uint16_t)CurValue;
			CurValue >>= 2;
			Len -= 2;
			CurPos += 2;
		}
		if(Len) {
			*(uint8_t *)&Buffer[CurPos] = (uint8_t)CurValue;
		}
	}
}

void __attribute__ ((constructor)) InitNautilusRand()
{
	struct stat statbuf;
	if(stat("flag", &statbuf) == 0) {
		NautilusInitRandFile("flag");
	}
	else {
		uint8_t RandData[512 / 8];
		getrandom(RandData, sizeof(RandData), 0);
		NautilusInitRandData(RandData, sizeof(RandData));
	}
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

include "sha512.h" include "WELL512a.h" include "NautilusRand.h" include  include  include  include  include  include  include  include  ifdef __cplusplus endif

**Expected:** The script's inputs and assumptions match the target.

### exploitation: NautilusRand

Run the documented NautilusRand script with challenge-specific values.

```c
#include "sha512.h"
#include "WELL512a.h"
#include "NautilusRand.h"

#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#ifdef __cplusplus
extern "C" {
#endif

void NautilusInitRandFile(const char *Filename)
{
	int fd;
	off_t FileSize;
	uint8_t *Data;

	//open up the file and process it into the rand data function
	fd = open(Filename, O_RDONLY);
	if(fd = 4) {
			*(uint32_t *)&Buffer[CurPos] = (uint32_t)CurValue;
			CurValue >>= 32;
			Len -= 4;
			CurPos += 4;
		}
		if(Len >= 2) {
			*(uint16_t *)&Buffer[CurPos] = (uint16_t)CurValue;
			CurValue >>= 2;
			Len -= 2;
			CurPos += 2;
		}
		if(Len) {
			*(uint8_t *)&Buffer[CurPos] = (uint8_t)CurValue;
		}
	}
}

void __attribute__ ((constructor)) InitNautilusRand()
{
	struct stat statbuf;
	if(stat("/flag", &statbuf) == 0) {
		NautilusInitRandFile("/flag");
	}
	else {
		uint8_t RandData[512 / 8];
		getrandom(RandData, sizeof(RandData), 0);
		NautilusInitRandData(RandData, sizeof(RandData));
	}
}

#ifdef __cplusplus
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2022`
- Path: `NautilusRand/NautilusRand.c`
- Commit: `105a488841f4a22d3eef023622a3e2521923569d`
- URL: https://github.com/Nautilus-Institute/finals-2022/blob/105a488841f4a22d3eef023622a3e2521923569d/NautilusRand/NautilusRand.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/sokoban/src/NautilusRand.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
