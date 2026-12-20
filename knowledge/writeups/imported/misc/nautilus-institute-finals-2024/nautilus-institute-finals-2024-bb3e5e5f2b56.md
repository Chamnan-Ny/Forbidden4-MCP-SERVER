# kv

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1874EA0BD4FD1948`
> Repository: Nautilus-Institute/finals-2024
> Original path: bisbeebee/src/db/kv.c
> Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/bisbeebee/src/db/kv.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Finals 2024
**Difficulty:** 

## Description

include  include  include "kv_list.h" define MAX_LIST_SIZE 128

## Concept

include  include  include "kv_list.h" define MAX_LIST_SIZE 128

## Objective

Use the documented kv script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- kv
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include "kv_list.h" define MAX_LIST_SIZE 128

**Expected:** The script's inputs and assumptions match the target.

### exploitation: kv

Run the documented kv script with challenge-specific values.

```c
#include 
#include 
#include "kv_list.h"

#define MAX_LIST_SIZE 128

int result = 0;

void store_data(const char *key, const void *data, size_t size)
{
  list_store_data(key, data, size);
  result = 1;
  if (list_get_size() >= MAX_LIST_SIZE) {
    // garbage collection
    result = 2;
    list_remove_bad_blocks();
  }
}

ssize_t load_data(const char *key, void *buffer, size_t buffer_size)
{
  return list_load_data(key, buffer, buffer_size);
}

void clear_db()
{
  if (list_get_size() == 0) {
    return;
  }
  clear_db();
}

void initialize()
{
  for (int i = 0; i < 5; ++i) {
    usleep(3000);
  }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2024`
- Path: `bisbeebee/src/db/kv.c`
- Commit: `f17456fed4ff40e6f4f1237ed4b82c242e52ec67`
- URL: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/bisbeebee/src/db/kv.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
