# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-154834ACC2C2E9C1`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/pwn/CSTutorial/dist/chall.c
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/pwn/CSTutorial/dist/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

include  include  include  include  define buffer_size 0x100 define num_files 3

## Concept

include  include  include  include  define buffer_size 0x100 define num_files 3

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  define buffer_size 0x100 define num_files 3

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
// gcc -Wl,-z,relro,-z,now chall.c -o chall

#include 
#include 
#include 
#include 

#define buffer_size 0x100
#define num_files 3

char prev[buffer_size] = {0};
char buf[buffer_size] = {0};
char backup[buffer_size] = {0};
char *buffers[num_files] = {buf, prev, backup};

FILE *fp;

int min(int a, int b) {
    return (a > b) ? b : a;
}

int main()
{
    setbuf(stdout, 0);

    puts("CS Intro: Constant, modify in place, modify not in place.");
    puts("First, you will modify a file's contents not in place.");
    puts("Next, you will modify a file's contents in place.");
    puts("Finally, I will demonstrate what constant means.");

    int i;
    char filename[10];
    for (i = 0; i  0x91)
    {
        puts("Sorry, you're asking too much.");
        exit(0);
    }
    else
    {
        chunk_ptr[bytes_read - 1] = 0;
    }

    puts("\nDemonstration 2:");
    printf("Modify in place:\nContent: ");
    i = (i - 1) % num_files;
    scanf("%s", buffers[i]);

    puts("\nDemonstration 3:");
    puts("Constant!");
    fread(buffers[j], 1, buffer_size, fp);  // fp was previously stored
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/pwn/CSTutorial/dist/chall.c`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/pwn/CSTutorial/dist/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
