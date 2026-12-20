# challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-65D4A811436A4763`
> Repository: LosFuzzys/GlacierCTF2025_writeups
> Original path: pwn/notally_safe/challenge/main.c
> Source: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/pwn/notally_safe/challenge/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

* If you want reproducible C builds don't use _TIME_, _FILE_ or LTO, they
 * require special treatment. This is optional.

## Concept

* If you want reproducible C builds don't use _TIME_, _FILE_ or LTO, they
 * require special treatment. This is optional.

## Objective

Use the documented challenge script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- challenge
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

* If you want reproducible C builds don't use _TIME_, _FILE_ or LTO, they
 * require special treatment. This is optional.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```c
/*
 * If you want reproducible C builds don't use _TIME_, _FILE_ or LTO, they
 * require special treatment. This is optional.
 */

#include 
#include 
#include 
#include 

#include 
#include 
#include 

#include 

#include "base64.h"
#include "input.h"
#include "notes.h"
#include "notes_store.h"

const char HEADER[] = \
  "     __      _        _ _       __        __      \n"
  "  /\\ \\ \\___ | |_ __ _| | |_   _/ _\\ __ _ / _| ___ \n"
  " /  \\/ / _ \\| __/ _` | | | | | \\ \\ / _` | |_ / _ \\\n"
  "/ /\\  / (_) | || (_| | | | |_| |\\ \\ (_| |  _|  __/\n"
  "\\_\\ \\/ \\___/ \\__\\__,_|_|_|\\__, \\__/\\__,_|_|  \\___|\n"
  "                          |___/                   \n";

struct NoteList* note_list = NULL;

bool add_note() {
  struct Note* note = note_new();
  if (!note) {
    printf("ERROR: Could not allocate note!\n");
    return false;
  }
  note->id = note_list_next_id(note_list);
  read_line("Please enter a title", note->title, sizeof(note->title));
  read_line("Please enter the content", note->content, sizeof(note->content));

  if (!note_list_insert(note_list, note)) {
    free(note);
    printf("ERROR: Could not insert note!\n");
    return false;
  }

  return true;
}
bool remove_note() {
  if (note_list->items == 0) {
    printf("No notes in list...\n");
    return true;
  }

  ssize_t sel = read_int("Please enter an ID", 0, note_list_next_id(note_list));

  if (!note_list_remove(note_list, sel)) {
    printf("ERROR: Could not remove note with ID %zd!\n", sel);
    return false;
  }
  return true;
}

void show_note() {
  if (note_list->items == 0) {
    printf("No notes in list...\n");
    return;
  }

  ssize_t sel = read_int("Please enter an ID", 0, note_list_next_id(note_list));

  struct Note* note = note_list_find(note_list, sel);
  if (!note) {
    printf("ERROR: Could not find note with %zd!\n", sel);
    return;
  }

  note_print(note, stdout);
}

void short_print_note(const struct Note* note, void* userdata) {
  printf("- [%6zu] - %s\n", note->id, note->title);
}
void list_notes() {
  printf("================================================================================\n");
  printf("    ID     - TITLE\n");
  note_list_for_each(note_list, short_print_note, NULL);
  printf("================================================================================\n");
}

bool export_notes() {
  char filename[128] = "/tmp/notally_safe_export.XXXXXX";

  int fd = mkstemp(filename);
  if (fd  76)
      how_much = 76;
    err = fwrite(outbuf + cnt, 1, how_much, stdout);
    puts("");
    if (err < 0) {
      printf("ERROR: Could not write note store!\n");
      goto err_free_bufs;
    }

    cnt += err;
  }

  err = SQLITE_OK;

err_free_bufs:
  free(inbuf);
  free(outbuf);
err_unlink:
  unlink(filename);

  return err == SQLITE_OK;
}

void notes_menu() {
  bool unsaved_changes = false;

  while (true) {
    printf("== NOTES MENU ==\n");
    printf("\n");
    printf("1. Add a new note\n");
    printf("2. Remove a note\n");
    printf("3. Show a note\n");
    printf("4. List all notes\n");
    printf("5. Export a notes store\n");
    printf("-----------------------\n");
    printf("6. Exit\n");

    ssize_t choice = read_int("choice?", 1, 6);

    switch (choice) {
      case 1:
        if (add_note())
          unsaved_changes = true;
        break;
      case 2:
        if (remove_note())
          unsaved_changes = true;
        break;
      case 3:
        show_note();
        break;
      case 4:
        list_notes();
        break;
      case 5:
        if (export_notes())
          unsaved_changes = false;
        break;
      case 6:
        if (unsaved_changes) {
          printf("WARNING: Some changes are unsaved!");
          choice = read_int("Discard (0/1)?", 0, 1);

          if (!choice)
            continue;
        }

        note_list_free(note_list);
        note_list = NULL;
        return;
    }
  }
}

int read_base64_file(char file[256]) {
  int fd = -1;

  ssize_t payload_cnt = read_int("Please enter the encoded size (including newlines)", 1, 256*1024);

  unsigned char* inbuf = malloc(payload_cnt);
  if (!inbuf) {
    printf("ERROR: Cannot allocate memory!\n");
    goto err_out;
  }
  unsigned char* outbuf = malloc(b64d_size(payload_cnt));
  if (!outbuf) {
    printf("ERROR: Cannot allocate memory!\n");
    goto err_free_inbuf;
  }

  ssize_t read_cnt = 0;
  printf("Please enter the base64-encoded content:\n");
  while (read_cnt < payload_cnt) {
    int res = read(0, inbuf+read_cnt, payload_cnt - read_cnt);

    if (res < 0) {
      perror("Failure while reading base64-encoded data!");
      abort();
    }

    read_cnt += res;
  }

  payload_cnt = b64_decode(inbuf, payload_cnt, outbuf);

  strncpy(file, "/tmp/notally_safe_import.XXXXXX", 256);
  fd = mkstemp(file);
  if (fd < 0) {
    perror("Could not open temp file!");
    goto err_free_outbuf;
  }

  int err = write(fd, outbuf, payload_cnt);
  if (err < 0) {
    perror("Could not write temp file!");
    close(fd);
    unlink(file);
    fd = -1;
    goto err_free_outbuf;
  }

err_free_outbuf:
  free(outbuf);
err_free_inbuf:
  free(inbuf);
err_out:
  return fd;
}

void start_from_scratch() {
  note_list = note_list_alloc();
  notes_menu();
}
void import_file() {
  char import_file[256];
  memset(import_file, '\0', sizeof(import_file));

  note_list = note_list_alloc();
  if (!note_list) {
    printf("ERROR: Could not allocate note list!\n");
    return;
  }

  printf("Please provide the notes store in base64-encoded form:\n");
  int fd = read_base64_file(import_file);
  if (fd < 0) {
    note_list_free(note_list);
    note_list = NULL;
    printf("Could not read notes store - returning...\n");
    return;
  }

  int err = load_notes(import_file, note_list);

  close(fd);
  unlink(import_file);

  if (err != SQLITE_OK) {
    printf("Could not load notes from the note store!\n");
    return;
  }

  notes_menu();
}

void init() {
  setvbuf(stdout, NULL, _IONBF, 0);
  setvbuf(stdin,  NULL, _IONBF, 0);
  setvbuf(stderr, NULL, _IONBF, 0);
}

int main(int argc, char** argv) {
  init();

  printf(HEADER);
  printf("\n");

  while (true) {
    printf("== MAIN MENU ==\n");
    printf("\n");
    printf("1. Start from scratch\n");
    printf("2. Import a notes store\n");
    printf("-----------------------\n");
    printf("3. Exit\n");

    ssize_t choice = read_int("choice?", 1, 3);

    switch(choice) {
      case 1:
        start_from_scratch();
        break;
      case 2:
        import_file();
        break;
      case 3:
        exit(0);
        break;
    }
  }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `LosFuzzys/GlacierCTF2025_writeups`
- Path: `pwn/notally_safe/challenge/main.c`
- Commit: `ee0cb9a353191591eb6ca5af1d81dcc05e15ab94`
- URL: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/pwn/notally_safe/challenge/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
