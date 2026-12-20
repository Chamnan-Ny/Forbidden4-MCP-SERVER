# target

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43E83C7564593079`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: rev/theseus/src/target.c
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/rev/theseus/src/target.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  include  include  include  include

## Concept

include  include  include  include  include  include

## Objective

Use the documented target script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- target
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: target

Run the documented target script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

int compare(char dat, int index) {
  char ans[] = "FLAGmlEAfh.i`,f_N)r?W^c$kx";
  if (dat == ans[index]) {
    return 1;
  } else {
    return 0;
  }
}

int main() {
  char input[50];

  int page_s = getpagesize();
  void *comp_add = (void *)compare;
  void *page_add = (void *)((unsigned long)(comp_add) & ~(page_s - 1));

  mprotect(page_add, page_s, PROT_READ | PROT_WRITE | PROT_EXEC);

  printf("Input flag: ");
  scanf("%s", input);

  int temp = 0;
  for (int i = 0; i = 4) {
      temp = (i * 11) % 15;
    }
    if (i <= 7) {
      ((unsigned char *)comp_add)[37 + (i)] =
          ((unsigned char *)comp_add)[37 + (i)] + temp;
    } else if (i <= 15) {
      ((unsigned char *)comp_add)[47 + (i - 8)] =
          ((unsigned char *)comp_add)[47 + (i - 8)] + temp;
    } else if (i <= 23) {
      ((unsigned char *)comp_add)[65 + (i - 16)] =
          ((unsigned char *)comp_add)[65 + (i - 16)] + temp;
    } else {
      ((unsigned char *)comp_add)[81 + (i - 24)] =
          ((unsigned char *)comp_add)[81 + (i - 24)] + temp;
    }
  }

  for (int i = 0; i < 26; i++) {
    if (compare(input[i], i) == 0) {
      printf("Incorrect.\n");
      return 1;
    }
  }
  printf("Correct!\n");
  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `rev/theseus/src/target.c`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/rev/theseus/src/target.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
