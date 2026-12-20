# shutdown

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84F273EE04D1B998`
> Repository: BSidesSF/ctf-2023-release
> Original path: getout1-warmup/challenge/level3-finale/shutdown.c
> Source: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/getout1-warmup/challenge/level3-finale/shutdown.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2023 Release
**Difficulty:** 

## Description

include  include  include  include  define FLAG_FILE "/ctf/level3-flag.txt" define NARRATIVE_FILE "/ctf/level3-narrative.txt"

## Concept

include  include  include  include  define FLAG_FILE "/ctf/level3-flag.txt" define NARRATIVE_FILE "/ctf/level3-narrative.txt"

## Objective

Use the documented shutdown script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- shutdown
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  define FLAG_FILE "/ctf/level3-flag.txt" define NARRATIVE_FILE "/ctf/level3-narrative.txt"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: shutdown

Run the documented shutdown script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define FLAG_FILE "/ctf/level3-flag.txt"
#define NARRATIVE_FILE "/ctf/level3-narrative.txt"

void print_file(char *filename) {
  uint8_t buffer[1024];
  memset(buffer, 0, 1024);
  FILE *f = fopen(filename, "r");

  if(!f) {
    printf("File not found (please report!): %s\n", filename);
  } else {
    fread(buffer, 1, 1023, f);
    fclose(f);

    printf("%s\n", buffer);
  }
}

int main(int argc, char *argv[]) {
  print_file(NARRATIVE_FILE);
  printf("Flag: ");
  print_file(FLAG_FILE);

  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `BSidesSF/ctf-2023-release`
- Path: `getout1-warmup/challenge/level3-finale/shutdown.c`
- Commit: `d70810417443c014be4496ece97787db2d75e7ee`
- URL: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/getout1-warmup/challenge/level3-finale/shutdown.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
