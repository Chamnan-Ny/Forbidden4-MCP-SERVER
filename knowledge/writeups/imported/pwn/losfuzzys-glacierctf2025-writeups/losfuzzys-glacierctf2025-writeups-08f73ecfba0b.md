# input

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5BCB315D5EF0C659`
> Repository: LosFuzzys/GlacierCTF2025_writeups
> Original path: pwn/notally_safe/challenge/input.c
> Source: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/pwn/notally_safe/challenge/input.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

void read_lines(const char* prompt, char* buf, size_t buf_max) {
  char new_prompt[strlen(prompt) + 24];
  snprintf(new_prompt, sizeof(new_prompt), "%s (empty line to quit)", prompt);
}

## Concept

void read_lines(const char* prompt, char* buf, size_t buf_max) {
  char new_prompt[strlen(prompt) + 24];
  snprintf(new_prompt, sizeof(new_prompt), "%s (empty line to quit)", prompt);
}

## Objective

Use the documented input script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- input
- binary_exploitation

## Phases

### analysis: Review the documented script

void read_lines(const char* prompt, char* buf, size_t buf_max) {
  char new_prompt[strlen(prompt) + 24];
  snprintf(new_prompt, sizeof(new_prompt), "%s (empty line to quit)", prompt);
}

**Expected:** The script's inputs and assumptions match the target.

### exploitation: input

Run the documented input script with challenge-specific values.

```c
#include "input.h"
#include 
#include 
#include 

/*void read_lines(const char* prompt, char* buf, size_t buf_max) {
  char new_prompt[strlen(prompt) + 24];
  snprintf(new_prompt, sizeof(new_prompt), "%s (empty line to quit)", prompt);
}*/

void read_line(const char* prompt, char* buf, size_t buf_max) {
  printf("%s > ", prompt);
  fflush(stdout);

  if (NULL == fgets(buf, buf_max, stdin)) {
    perror("Failed to read line!");
    abort();
  }

  size_t len = strlen(buf);
  if (buf[len-1] == '\n')
    buf[len-1] = '\0';
}
ssize_t read_int(const char* prompt, ssize_t min, ssize_t max) {
  char buf[256];
  char* out_ptr;
  ssize_t res;

  while (true) {
    read_line(prompt, buf, sizeof(buf));
    res = strtoll(buf, &out_ptr, 10);

    if (*out_ptr == '\0') {
      if (res >= min && res <= max) {
        return res;
      } else {
        printf("ERROR: Number not in range: %zd <= i <= %zd\n", min, max);
      }
    } else {
      printf("ERROR: Invalid number!\n");
    }
  }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `LosFuzzys/GlacierCTF2025_writeups`
- Path: `pwn/notally_safe/challenge/input.c`
- Commit: `ee0cb9a353191591eb6ca5af1d81dcc05e15ab94`
- URL: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/pwn/notally_safe/challenge/input.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
