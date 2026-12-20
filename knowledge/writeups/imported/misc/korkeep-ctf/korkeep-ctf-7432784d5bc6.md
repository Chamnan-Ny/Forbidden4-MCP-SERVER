# baby bof

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5B300453AB6B8675`
> Repository: korkeep/CTF
> Original path: level1/baby-bof/deploy/baby-bof.c
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/baby-bof/deploy/baby-bof.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF
**Difficulty:** 

## Description

include  include  include  include  include  include  include

## Concept

include  include  include  include  include  include  include

## Objective

Use the documented baby bof script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- baby bof
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: baby bof

Run the documented baby bof script with challenge-specific values.

```c
// gcc -o baby-bof baby-bof.c -fno-stack-protector -no-pie
#include 
#include 
#include 
#include 
#include 
#include 
#include 

void proc_init ()
{
  setvbuf (stdin, 0, 2, 0); setvbuf (stdout, 0, 2, 0);
  setvbuf (stderr, 0, 2, 0);
}

void win () 
{
  char flag[100] = {0,};
  int fd;
  puts ("You mustn't be here! It's a vulnerability!");

  fd = open ("./flag", O_RDONLY);
  read(fd, flag, 0x60);
  puts(flag);
  exit(0);
}

long count;
long value;
long idx = 0;
int main ()
{
  char name[16];

  // don't care this init function
  proc_init (); 

  printf ("the main function doesn't call win function (0x%lx)!\n", win);

  printf ("name: ");
  scanf ("%15s", name);

  printf ("GM GA GE GV %s!!\n: ", name);

  printf ("|  addr\t\t|  value\t\t|\n");
  for (idx = 0; idx < 0x10; idx++) {
    printf ("|  %lx\t|  %16lx\t|\n", name + idx *8, *(long*)(name + idx*8));
  }

  printf ("hex value: ");
  scanf ("%lx%c", &value);

  printf ("integer count: ");
  scanf ("%d%c", &count);

  for (idx = 0; idx < count; idx++) {
    *(long*)(name+idx*8) = value;
  }

  
  printf ("|  addr\t\t|  value\t\t|\n");
  for (idx = 0; idx < 0x10; idx++) {
    printf ("|  %lx\t|  %16lx\t|\n", name + idx *8, *(long*)(name + idx*8));
  }

  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `korkeep/CTF`
- Path: `level1/baby-bof/deploy/baby-bof.c`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/baby-bof/deploy/baby-bof.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
