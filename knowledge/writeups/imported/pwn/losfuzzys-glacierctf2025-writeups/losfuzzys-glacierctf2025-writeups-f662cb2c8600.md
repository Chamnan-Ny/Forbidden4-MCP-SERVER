# notes store

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0B82A5B75FA2506`
> Repository: LosFuzzys/GlacierCTF2025_writeups
> Original path: pwn/notally_safe/challenge/notes_store.c
> Source: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/pwn/notally_safe/challenge/notes_store.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include "notes.h" include  include  include  include  include  include  include  include

## Concept

include "notes.h" include  include  include  include  include  include  include  include

## Objective

Use the documented notes store script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- notes store
- binary_exploitation
- SQLite

## Tools

strings

## Phases

### analysis: Review the documented script

include "notes.h" include  include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: notes store

Run the documented notes store script with challenge-specific values.

```c
#include "notes.h"
#include 
#include 
#include 
#include 
#include 
#include 

#include 
#include 

int open_sqlite_db_very_safe(const char* path, sqlite3 **out_db) {
  int err;
  sqlite3 *db;

  err = sqlite3_open(path, &db);
  if (err != SQLITE_OK)
    goto err_close;

  err = sqlite3_db_config(db, SQLITE_DBCONFIG_TRUSTED_SCHEMA, 0, NULL);
  if (err != SQLITE_OK)
    goto err_close;
  err = sqlite3_db_config(db, SQLITE_DBCONFIG_ENABLE_TRIGGER, 0, NULL);
  if (err != SQLITE_OK)
    goto err_close;
  err = sqlite3_db_config(db, SQLITE_DBCONFIG_ENABLE_VIEW, 0, NULL);
  if (err != SQLITE_OK)
    goto err_close;
  err = sqlite3_db_config(db, SQLITE_DBCONFIG_DEFENSIVE, 1, NULL);
  if (err != SQLITE_OK)
    goto err_close;

  char *errmsg;
  err = sqlite3_exec(db, "PRAGMA integrity_check; PRAGMA cell_size_check=ON; PRAGMA mmap_size=0", NULL, NULL, &errmsg);
  if (errmsg) {
    printf("ERROR: intagrity checks failed: %s\n", errmsg);
    sqlite3_free(errmsg);
  }
  if (err != SQLITE_OK)
    goto err_close;

  *out_db = db;
  return SQLITE_OK;

err_close:
  printf("ERROR: could not open database: %s\n", sqlite3_errstr(err));

  sqlite3_close(db);
  *out_db = NULL;
  return err;
}

struct iter_insert_data {
  sqlite3* db;
  sqlite3_stmt* stmt;
  bool all_ok;
};
void iter_insert_into(const struct Note* note, void* userdata) {
  struct iter_insert_data* data = userdata;
  int err;

  sqlite3_reset(data->stmt);

  err = sqlite3_bind_int64(data->stmt, 1, note->id);
  if (err != SQLITE_OK) {
    printf("ERROR: Could not bind ID: %s\n", sqlite3_errmsg(data->db));
    data->all_ok = false;
    return;
  }

  sqlite3_bind_text(data->stmt, 2, note->title, -1, NULL);
  if (err != SQLITE_OK) {
    printf("ERROR: Could not bind title: %s\n", sqlite3_errmsg(data->db));
    data->all_ok = false;
    return;
  }

  sqlite3_bind_text(data->stmt, 3, note->content, -1, NULL);
  if (err != SQLITE_OK) {
    printf("ERROR: Could not bind content: %s\n", sqlite3_errmsg(data->db));
    data->all_ok = false;
    return;
  }

  err = sqlite3_step(data->stmt);
  if (err != SQLITE_DONE) {
    printf("ERROR: Failed inserting data: %s\n", sqlite3_errmsg(data->db));
    data->all_ok = false;
    return;
  }

}

int save_notes(const char* path, struct NoteList* note_list) {
  int err = 0;
  sqlite3 *db;

  err = open_sqlite_db_very_safe(path, &db);
  if (err != SQLITE_OK) {
    goto err_out;
  }

  char* errmsg = NULL;
  err = sqlite3_exec(db, NOTES_TABLE_SCHEMA, NULL, NULL, &errmsg);
  if (errmsg) {
    printf("ERROR: Could not create table!\n");
    puts(errmsg);
    sqlite3_free(errmsg);
  }
  if (err != SQLITE_OK) {
    goto err_close_conn;
  }

  sqlite3_stmt* stmnt;
  err = sqlite3_prepare_v2(db, "INSERT INTO notes VALUES (?, ?, ?)", -1, &stmnt, NULL);
  if (err != SQLITE_OK) {
    printf("ERROR: Could not prepare statement: %s\n", sqlite3_errmsg(db));
    goto err_close_conn;
  }

  struct iter_insert_data data = {
    .db = db,
    .stmt = stmnt,
    .all_ok = true,
  };

  note_list_for_each(note_list, iter_insert_into, &data);

  sqlite3_finalize(stmnt);

  if (!data.all_ok)
    err = SQLITE_ERROR;

err_close_conn:
  sqlite3_close(db);
err_out:
  return err;
}

static int table_schema_check_callback(void* table_sql, int num_cols, char** col_data ,char** col_names) {
  assert(num_cols == 1);
  assert(!strcmp(col_names[0], "sql"));

  *((char**) table_sql) = strdup(col_data[0]);

  return SQLITE_OK;
}
static int validate_schema(sqlite3* db) {
  int err;
  char *table_schema = NULL;

  err = sqlite3_exec(db, "SELECT sql FROM sqlite_schema WHERE type='table' AND name='notes'", table_schema_check_callback, &table_schema, NULL);
  if (err != SQLITE_OK || table_schema == NULL) {
    printf("ERROR: Schema validation failed: %s\n", sqlite3_errstr(err));
    goto err_out;
  }
  err = strcmp(table_schema, NOTES_TABLE_SCHEMA);
  if (err) {
    printf("ERROR: Schema validation failed: invalid schema: %s\n", table_schema);
    err = SQLITE_SCHEMA;
    goto err_free_schema;
  }

err_free_schema:
  free(table_schema);
err_out:
  return err;
}

int load_notes(const char* path, struct NoteList* out_note_list) {
  int err = 0;
  sqlite3* db;

  err = open_sqlite_db_very_safe(path, &db);

  err = validate_schema(db);
  if (err != SQLITE_OK) {
    goto err_close_db;
  }

  // TODO: Easier way: First query count of notes, then pre-allocate, then statement

  // https://www.sqlite.org/datatype3.html#affinity_name_examples
  // "Note that numeric arguments in parentheses that following the type name (ex: "VARCHAR(255)") are ignored by SQLite -
  // SQLite does not impose any length restrictions (other than the large global SQLITE_MAX_LENGTH limit) on the length of strings,
  // BLOBs or numeric values."
  //
  // Oh no, would be a shame if we would just rely on the 256 characters we've set in the column type :(
  sqlite3_stmt *stmnt;
  err = sqlite3_prepare_v2(db, "SELECT * FROM notes;", -1, &stmnt, NULL);
  if (err != SQLITE_OK) {
    printf("ERROR: Could not prepare reading notes: %s\n", sqlite3_errstr(err));
    goto err_close_db;
  }

  while ((err = sqlite3_step(stmnt)) != SQLITE_DONE) {
    if (err != SQLITE_ROW) {
      printf("ERROR: failed to read row data: %s\n", sqlite3_errstr(err));
      goto err_finalize_schema;
    }

    const unsigned char* title = sqlite3_column_text(stmnt, 1);
    const unsigned char* text = sqlite3_column_text(stmnt, 2);

    struct Note* note = note_new();
    note->id = sqlite3_column_int64(stmnt, 0);
    memcpy(note->title, title, sqlite3_column_bytes(stmnt, 1));
    memcpy(note->content, text, sqlite3_column_bytes(stmnt, 2));

    if (!note_list_insert(out_note_list, note)) {
      printf("ERROR: Could not insert not %s into list!\n", note->title);
      note_free(note);
    } else {
      printf(" -- imported note %zu : %s\n", note->id, note->title);
    }
  }

  err = SQLITE_OK;

err_finalize_schema:
  sqlite3_finalize(stmnt);
err_close_db:
  sqlite3_close(db);
err_out:
  return err;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `LosFuzzys/GlacierCTF2025_writeups`
- Path: `pwn/notally_safe/challenge/notes_store.c`
- Commit: `ee0cb9a353191591eb6ca5af1d81dcc05e15ab94`
- URL: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/pwn/notally_safe/challenge/notes_store.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
