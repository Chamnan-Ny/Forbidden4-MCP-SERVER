# pwn200 shellingfolder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8428BF28F9B1D15`
> Repository: pwning/public-writeup
> Original path: hitcon2016/pwn200-shellingfolder/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/pwn200-shellingfolder/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Hitcon 2016
**Difficulty:** 

## Description

This challenge is a standard remote x86-64 pwnable, with all protections on (NX, PIE, canaries, and full relro). A libc.so was provided (as with most other chals this CTF, the platform is just Ubuntu 16.04). Despite the service being themed after folder & file creation, it does not do any filesystem i/o; it just manipulates structs on the heap.

## Concept

This challenge is a standard remote x86-64 pwnable, with all protections on (NX, PIE, canaries, and full relro). A libc.so was provided (as with most other chals this CTF, the platform is just Ubuntu 16.04). Despite the service being themed after folder & file creation, it does not do any filesystem i/o; it just manipulates structs on the heap.

## Objective

Reproduce the documented solution for pwn200 shellingfolder and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing
- Reversing (command 2)

## Tools

file

## Phases

### analysis: Reversing

The program allows you to manipulate a tree of allocated structs that represent a directory hierarchy. The struct is: The only relevant function is in sub_1334, the "6.Caculate the size of folder" function, that we can call on a directory we've set up.

Documented artifact:
struct obj {
  struct obj *children[10]; // these are just left null for files
  struct obj *parent;
  char name[32]; // size limit is 31 on entry; cannot be edited.
  int64_t size; // User chooses size of files on creation
                 // Folders get sum of child sizes upon request.
  int32_t is_folder; // Set to 1 if obj represents a folder, 0 for file.
  char padding[4]; // unused
};

### analysis: Reversing (command 2)

The program allows you to manipulate a tree of allocated structs that represent a directory hierarchy. The struct is: The only relevant function is in sub_1334, the "6.Caculate the size of folder" function, that we can call on a directory we've set up.

Documented artifact:
void sub_1334(obj *folder) {
  // I've left out printf()s and other things.
  char stackbuf[24] = {0}; // This buffer is too small!
  int64_t *ptr = 0; // Comes right after stackbuf

  for(int i = 0; i children[i]) continue;
    ptr = &folder->total_size;
    register char *name = dir->children[i]->name; // We control 31 bytes of name.
    memcpy(stackbuf, name, strlen(name)); // This call can clobber ptr.
    if(!folder->children[i]->is_folder)
      *ptr += folder->children[i]->size; // We control the size (as an int32_t).
  }
}

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2016/pwn200-shellingfolder/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/pwn200-shellingfolder/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
