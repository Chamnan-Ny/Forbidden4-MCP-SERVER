# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0BC42BAA0616C204`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: SpeakingWithHands/src/main.c
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/SpeakingWithHands/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

include  include  include  include  include  include "bin.h" define FLAG_LEN 15

## Concept

include  include  include  include  include  include "bin.h" define FLAG_LEN 15

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include "bin.h" define FLAG_LEN 15

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include "bin.h"
#define FLAG_LEN 15

typedef int func(void *ptr, void *fun, int offset, int size);

void print_flag(char * realFlag) {
  asm("sub $8, %rsp"); // align stack
  printf("<REDACTED_FLAG>", realFlag);
}

char license[30];
void *lib_functions_and_flag[] = {malloc, free, print_flag, ";?QKKGg!E:Cn[[\\", license};
void *code_area;

char instr[] = {
    'x', 'y', '!', 'a', '1', 'r', 'O', 'l', '2', 'W', 'S', 'b', '?', 'j', 'h'};
int mapping[] = {0x5e, 0x6e, 0x7e, 0x8e, 0x9e, 0xae, 0xba, 0xc6, 0xd5, 0xe4, 0xf3, 0x10f, 0x139, 0x14d, 0x15f, 0x171, 0x17d};

int get_offset(char i)
{
  int c = 0;

  while (c  English traslator \nWARNING: this is a paid software, you need a VALID license key \nInsert license: ");

  fgets(license, 30, stdin);

  if (strlen(license) != FLAG_LEN+1)
  {
    return 1;
  }

  if (ptrace(PTRACE_TRACEME, 0, NULL, 0) == -1)
    return 1;

  while (license_ptr < license + FLAG_LEN)
  {
    offset = get_offset(*license_ptr);

    license_ptr += ((func *)code_area)(license_ptr, lib_functions_and_flag, mapping[offset], mapping[offset+1] - mapping[offset]);
  }

  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `SpeakingWithHands/src/main.c`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/SpeakingWithHands/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
