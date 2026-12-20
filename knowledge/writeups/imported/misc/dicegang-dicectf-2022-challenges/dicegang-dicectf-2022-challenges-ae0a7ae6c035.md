# victim

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E1660FB1ABFD8E74`
> Repository: DiceGang/dicectf-2022-challenges
> Original path: misc/cache-on-the-side/victim.c
> Source: https://github.com/DiceGang/dicectf-2022-challenges/blob/bd2e6689d75a7acc3de74b206f5614573b1dd242/misc/cache-on-the-side/victim.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Dicectf 2022 Challenges
**Difficulty:** 

## Description

include "fake_flag.h" include  include  include  include  include  define WAYS_MAX 16 define LOOP_MAX 1<<21

## Concept

include "fake_flag.h" include  include  include  include  include  define WAYS_MAX 16 define LOOP_MAX 1<<21

## Objective

Use the documented victim script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- victim
- miscellaneous

## Phases

### analysis: Review the documented script

include "fake_flag.h" include  include  include  include  include  define WAYS_MAX 16 define LOOP_MAX 1<<21

**Expected:** The script's inputs and assumptions match the target.

### exploitation: victim

Run the documented victim script with challenge-specific values.

```c
#include "fake_flag.h"
#include 
#include 
#include 
#include 
#include 

#define WAYS_MAX 16
#define LOOP_MAX 1<<21

char * get_huge_page() {
	void *ptr = NULL ;
	int hugepage_size = 1 << 21;
	if ( posix_memalign(&ptr , hugepage_size , hugepage_size ) ) {
		perror("posix_memalign") ;
	}
	madvise(ptr, hugepage_size, MADV_HUGEPAGE);
	return (char *)ptr;
}

int main(int argc, char **argv)
{
	char * addr_base = get_huge_page();

	char c;
	char * ptr;
	int i = 0;
	int loops = 0;
	int way = 0;

	while (true) {

		for (i = 0; i < flag_len; i ++) {
			c = flag[i];
			printf("%c\n", c);

			ptr = addr_base + c*64;

			for (loops = 0; loops < LOOP_MAX; loops++) {
				for (way = 0; way<WAYS_MAX; way++)
					(*(ptr+ (way*1024*64)))++;
			}
		}
	}
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

include "flag.h" include  include  include  include  include  define WAYS_MAX 16 define LOOP_MAX 1<<21

**Expected:** The script's inputs and assumptions match the target.

### exploitation: victim

Run the documented victim script with challenge-specific values.

```c
#include "flag.h"
#include 
#include 
#include 
#include 
#include 

#define WAYS_MAX 16
#define LOOP_MAX 1<<21

char * get_huge_page() {
	void *ptr = NULL ;
	int hugepage_size = 1 << 21;
	if ( posix_memalign(&ptr , hugepage_size , hugepage_size ) ) {
		perror("posix_memalign") ;
	}
	madvise(ptr, hugepage_size, MADV_HUGEPAGE);
	return (char *)ptr;
}

int main(int argc, char **argv)
{
	char * addr_base = get_huge_page();

	char c;
	char * ptr;
	int i = 0;
	int loops = 0;
	int way = 0;

	while (true) { //It never ends! Let everyone try this challenge

		for (i = 0; i < flag_len; i ++) { //Step through each charcter of the flag
			c = flag[i];
			printf("%c\n", c);

			ptr = addr_base + c*64; //TODO find excuse for doing this math? Maybe store stuff in upper bits just for fun?

			//evict the target for ~1s of real time
			for (loops = 0; loops < LOOP_MAX; loops++) {
				for (way = 0; way<WAYS_MAX; way++)
					(*(ptr+ (way*1024*64)))++;
					//Offsets of 1024*64 - hit specific cache ways.
			}
		}
	}
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `DiceGang/dicectf-2022-challenges`
- Path: `misc/cache-on-the-side/victim.c`
- Commit: `bd2e6689d75a7acc3de74b206f5614573b1dd242`
- URL: https://github.com/DiceGang/dicectf-2022-challenges/blob/bd2e6689d75a7acc3de74b206f5614573b1dd242/misc/cache-on-the-side/victim.c
- Source: https://github.com/DiceGang/dicectf-2022-challenges/blob/bd2e6689d75a7acc3de74b206f5614573b1dd242/misc/cache-on-the-side/worker_server/victim/victim.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
