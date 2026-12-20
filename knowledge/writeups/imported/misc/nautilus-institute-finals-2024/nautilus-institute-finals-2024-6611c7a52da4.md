# kv hashmap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4DE213BD9F54D90A`
> Repository: Nautilus-Institute/finals-2024
> Original path: bisbee/src/db/kv_hashmap.c
> Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/bisbee/src/db/kv_hashmap.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Finals 2024
**Difficulty:** 

## Description

include  include  include  include "kv_hashmap.h"

## Concept

include  include  include  include "kv_hashmap.h"

## Objective

Use the documented kv hashmap script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- kv hashmap
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include "kv_hashmap.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: kv hashmap

Run the documented kv hashmap script with challenge-specific values.

```c
#include 
#include 
#include 
#include "kv_hashmap.h"

void hh_create(HashMap *hash_map)
{
  hash_map->count = 0;
  memset(hash_map->table, 0, sizeof(hash_map->table));
}

unsigned int hash(const char *key)
{
  unsigned int hash = 5381;
  while (*key) {
    hash = ((hash size > 8) {
    free(entry->u.data);
  }
}

inline void store_entry_data(Entry *entry, const void *data, size_t size)
{
  if (size > 8) {
    entry->u.data = malloc(size);
    memcpy(entry->u.data, data, size);
  } else {
    memcpy(entry->u.short_data, data, size);
  }
  entry->size = size;
}

void hh_store_data(HashMap *hash_map, const char *key, const void *data, size_t size)
{
  unsigned int index = hash(key);
  Entry *entry = &hash_map->table[index];
#ifdef DEBUG
  if (index == TABLE_SIZE || 1) {
    printf("index = %d\n", index);
    printf("entry = %p\n", entry);
  }
#endif

  // Check if key already exists, update if so
  Entry *last_entry = entry;
  while (entry != NULL && entry->size != 0) {
    if (strcmp(entry->key, key) == 0) {
      free_entry_data(entry);
      store_entry_data(entry, data, size);
      hash_map->count++;
      return;
    }
    last_entry = entry;
    entry = entry->next;
  }

  // Key does not exist, create a new entry
  if (last_entry == &hash_map->table[index]) {
    // write to the table itself
    last_entry->key = strdup(key);
    store_entry_data(last_entry, data, size);
    last_entry->next = NULL;
    hash_map->count++;
    return;
  }

  entry = (Entry*)malloc(sizeof(Entry));
  entry->key = strdup(key);
  store_entry_data(entry, data, size);
  entry->next = NULL;
  last_entry->next = entry;
  hash_map->count++;
}

int hh_load_data(HashMap *hash_map, const char *key, void *buffer, size_t buffer_size)
{
  unsigned int index = hash(key);
  Entry *entry = &hash_map->table[index];

  while (entry != NULL && entry->size != 0) {
    if (strcmp(entry->key, key) == 0) {
      if (buffer_size size) {
        return -1; // Buffer too small
      }
      if (entry->size u.short_data, entry->size);
      } else {
        memcpy(buffer, entry->u.data, entry->size);
      }
      return entry->size;
    }
    entry = entry->next;
  }

  return -1; // Key not found
}

void hh_clear_db(HashMap *hash_map)
{
  for (int i = 0; i table[i];
    while (entry != NULL) {
      Entry *temp = entry;
      entry = entry->next;
      free(temp->key);
      if (temp->size > 8) {
        free(temp->u.data);
      }
      if (temp != &hash_map->table[i]) {
        // freeable
        free(temp);
      }
    }
    hash_map->table[i].size = 0;
  }
  hash_map->count = 0;
}

void free_hash_map(HashMap *hash_map)
{
  hh_clear_db(hash_map);
}

int hh_get_size(HashMap* hash_map)
{
  return hash_map->count;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2024`
- Path: `bisbee/src/db/kv_hashmap.c`
- Commit: `f17456fed4ff40e6f4f1237ed4b82c242e52ec67`
- URL: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/bisbee/src/db/kv_hashmap.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
