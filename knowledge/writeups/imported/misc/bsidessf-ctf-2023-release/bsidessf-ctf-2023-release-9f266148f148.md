# rpcping

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F7118EBC61C9C3A9`
> Repository: BSidesSF/ctf-2023-release
> Original path: getout1-warmup/challenge/services/ping/rpcping.c
> Source: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/getout1-warmup/challenge/services/ping/rpcping.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2023 Release
**Difficulty:** 

## Description

include  include  include  include "../../lib/libgetout.h" define FLAG_FILE "./level1-flag.txt" define NARRATIVE_FILE "./level1-narrative.txt"

## Concept

include  include  include  include "../../lib/libgetout.h" define FLAG_FILE "./level1-flag.txt" define NARRATIVE_FILE "./level1-narrative.txt"

## Objective

Use the documented rpcping script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- rpcping
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include "../../lib/libgetout.h" define FLAG_FILE "./level1-flag.txt" define NARRATIVE_FILE "./level1-narrative.txt"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: rpcping

Run the documented rpcping script with challenge-specific values.

```c
#include 
#include 
#include 

#include "../../lib/libgetout.h"

#define FLAG_FILE "./level1-flag.txt"
#define NARRATIVE_FILE "./level1-narrative.txt"

int main(int argc, char *argv[])
{
  int s = atoi(argv[1]);

  packet_body_t *response = packet_body_create_empty();
  packet_body_add_int(response, 0);
  packet_body_add_file(response, FLAG_FILE, 1);
  packet_body_add_file(response, NARRATIVE_FILE, 0);
  packet_body_send(s, 2, response);
  packet_body_destroy(response);

  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `BSidesSF/ctf-2023-release`
- Path: `getout1-warmup/challenge/services/ping/rpcping.c`
- Commit: `d70810417443c014be4496ece97787db2d75e7ee`
- URL: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/getout1-warmup/challenge/services/ping/rpcping.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
