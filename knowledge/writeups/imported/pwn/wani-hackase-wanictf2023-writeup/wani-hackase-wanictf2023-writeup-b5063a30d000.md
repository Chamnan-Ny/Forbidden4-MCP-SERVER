# 09. Copy & Paste

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E41770548506C1FB`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: pwn/copy_paste/README.md
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/pwn/copy_paste/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

メモの作成、閲覧、削除ができるheapの典型問題です。 メモをコピー&ペーストする機能を独自実装してみました。 nc copy-paste-pwn.wanictf.org 9009 It is a typical heap challenge where one can create, view and delete notes. I have tried to implement a custom feature that enables copying and pasting of notes. nc copy-paste-pwn.wanictf.org 9009

## Concept

メモの作成、閲覧、削除ができるheapの典型問題です。 メモをコピー&ペーストする機能を独自実装してみました。 nc copy-paste-pwn.wanictf.org 9009 It is a typical heap challenge where one can create, view and delete notes. I have tried to implement a custom feature that enables copying and pasting of notes. nc copy-paste-pwn.wanictf.org 9009

## Objective

Reproduce the documented solution for 09. Copy & Paste and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Dangling pointer
- Dangling pointer (command 2)
- Dangling pointer (command 3)
- Heap overflow

## Tools

netcat, file

## Phases

### analysis: Dangling pointer

In this challenge, notes are managed by an array of note structures. Each note structure consists of the size of the note and a pointer to the content of the note. The content of the note is recorded in dynamically allocated memory by malloc(). Here, we will confirm the implementation of copy() from the source code. Thus, copy() does not actually copy the contents of the note, but rather duplicates the note structure into the global variable copied. Next, let's confirm the implementation of dele

```c
typedef struct note {
  int size;
  char *ptr;
} note_t;
```

**Expected:** show(), which now contains the content of copied.

### analysis: Dangling pointer (command 2)

In this challenge, notes are managed by an array of note structures. Each note structure consists of the size of the note and a pointer to the content of the note. The content of the note is recorded in dynamically allocated memory by malloc(). Here, we will confirm the implementation of copy() from the source code. Thus, copy() does not actually copy the contents of the note, but rather duplicates the note structure into the global variable copied. Next, let's confirm the implementation of dele

```c
void copy() {
  int idx;
  if ((idx = get_idx()) == -1)
    return;
  if (is_empty(idx))
    return;
  copied = list[idx];
  printf("Done!\n");
}
```

**Expected:** show(), which now contains the content of copied.

### analysis: Dangling pointer (command 3)

In this challenge, notes are managed by an array of note structures. Each note structure consists of the size of the note and a pointer to the content of the note. The content of the note is recorded in dynamically allocated memory by malloc(). Here, we will confirm the implementation of copy() from the source code. Thus, copy() does not actually copy the contents of the note, but rather duplicates the note structure into the global variable copied. Next, let's confirm the implementation of dele

```c
void delete () {
  int idx;
  if ((idx = get_idx()) == -1)
    return;
  if (is_empty(idx))
    return;
  free(list[idx].ptr);
  list[idx].size = 0;
  list[idx].ptr = NULL;
  printf("Done!\n");
}
```

**Expected:** show(), which now contains the content of copied.

### analysis: Heap overflow

By adjusting the size and content of the note, a heap overflow can occur within paste(). paste() works roughly as follows: 1. Select the note to paste into. 2. Allocate memory for a new note that is the size of the selected note plus the size of the note stored in copied. 3. Combine the contents of the selected note and the note stored in copied and store them in the newly allocated memory. 4. Delete the selected note and register the new note created in steps 2 and 3. The implementation is as f

```c
void paste() {
  int idx;
  note_t pasted;
  if ((idx = get_idx()) == -1)
    return;
  if (is_empty(idx))
    return;
  if (copied.ptr == NULL) {
    printf("Please copy a note before pasting!\n");
    return;
  }
  pasted.size = list[idx].size + copied.size;
  if (pasted.size  MAX_NOTE_SIZE) {
    printf("Invalid size!\nPaste failed!\n");
    return;
  }
  pasted.ptr = (char *)malloc(pasted.size);
  memset(pasted.ptr, 0, pasted.size);
  sprintf(pasted.ptr, "%s%s", list[idx].ptr, copied.ptr);
  free(list[idx].ptr);
  list[idx] = pasted;
  printf("Done!\n");
}
```

### analysis: Heap overflow (command 2)

By adjusting the size and content of the note, a heap overflow can occur within paste(). paste() works roughly as follows: 1. Select the note to paste into. 2. Allocate memory for a new note that is the size of the selected note plus the size of the note stored in copied. 3. Combine the contents of the selected note and the note stored in copied and store them in the newly allocated memory. 4. Delete the selected note and register the new note created in steps 2 and 3. The implementation is as f

Documented artifact:
0x561ef707e290  0x0000000000000000      0x0000000000000021      ........!.......
0x561ef707e2a0  0x4141414141414141      0x4141414141414141      AAAAAAAAAAAAAAAA
0x561ef707e2b0  0x4141414141414141      0x0000000000020d51      AAAAAAAAQ.......         <-- Top chunk

### analysis: Heap overflow (command 3)

By adjusting the size and content of the note, a heap overflow can occur within paste(). paste() works roughly as follows: 1. Select the note to paste into. 2. Allocate memory for a new note that is the size of the selected note plus the size of the note stored in copied. 3. Combine the contents of the selected note and the note stored in copied and store them in the newly allocated memory. 4. Delete the selected note and register the new note created in steps 2 and 3. The implementation is as f

Documented artifact:
before
                                        0x0000000000000031      AAAAAAAA1.......
0x55b8bc6902e0  0x000000055b8bc690      0xb36247d8d5a8cb51      ...[....Q....Gb.         <-- tcachebins[0x30][0/1]
0x55b8bc6902f0  0x0000000000000000      0x0000000000000000      ................
0x55b8bc690300  0x0000000000000000      0x0000000000000021      ........!.......
0x55b8bc690310  0x000a6d6974636976      0x0000000000000000      victim..........         <-- victim chunk
0x55b8bc690320  0x0000000000000000      0x0000000000000021      ........!.......
0x55b8bc690330  0x7070616c7265766f      0x00000000000a6465      overlapped......         <-- overlapped chunk
0x55b8bc690340  0x0000000000000000

after
                                        0x0000000000000031      AAAAAAAA1.......
0x55b8bc6902e0  0x4141414141414141      0x4141414141414141      AAAAAAAAAAAAAAAA
0x55b8bc6902f0  0x4141414141414141      0x4141414141414131      AAAAAAAA1AAAAAAA
0x55b8bc690300  0x414141414141

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `pwn/copy_paste/README.md`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/pwn/copy_paste/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
