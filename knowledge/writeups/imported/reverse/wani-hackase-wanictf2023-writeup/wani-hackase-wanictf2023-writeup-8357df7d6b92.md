# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22A65FCEBDC8C39D`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: rev/fermat/src/chall.c
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/rev/fermat/src/chall.c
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

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

bool check(uint32_t a, uint32_t b, uint32_t c) {
  if (a > 0x00) & 0xff;
    buffer[4 * i + 1] = ((flag[i] ^ 0x0000b000U) >> 0x08) & 0xff;
    buffer[4 * i + 2] = ((flag[i] ^ 0x00c00000U) >> 0x10) & 0xff;
    buffer[4 * i + 3] = ((flag[i] ^ 0xb0000000U) >> 0x18) & 0xff;
  }
  printf("%s\n", buffer);
}

int main() {

  uint32_t a, b, c;
  printf("Input a> ");
  scanf("%u", &a);
  printf("Input b> ");
  scanf("%u", &b);
  printf("Input c> ");
  scanf("%u", &c);

  printf("(a, b, c) = (%u, %u, %u)\n", a, b, c);

  if (check(a, b, c)) {
    puts("wow :o");
    print_flag();
  } else {
    puts("Invalid value :(");
  }

  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `rev/fermat/src/chall.c`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/rev/fermat/src/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
