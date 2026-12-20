# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8535D77A5D64F57`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/pwn/babySheep/dist/chall.c
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/pwn/babySheep/dist/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

include  include  include  include  define NUM_TEXTS 10 define NUM_HEADERFOOTER_BYTES 24 // 16 header + 8 footer define MAX_BUFFER_SIZE 0x500

## Concept

include  include  include  include  define NUM_TEXTS 10 define NUM_HEADERFOOTER_BYTES 24 // 16 header + 8 footer define MAX_BUFFER_SIZE 0x500

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  define NUM_TEXTS 10 define NUM_HEADERFOOTER_BYTES 24 // 16 header + 8 footer define MAX_BUFFER_SIZE 0x500

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
// gcc chall.c -o chall

#include 
#include 
#include 
#include 

#define NUM_TEXTS 10
#define NUM_HEADERFOOTER_BYTES 24 // 16 header + 8 footer
#define MAX_BUFFER_SIZE 0x500

struct text
{
    char header[16];
    char buffer[];
    // There are actually 8 more footer bytes here, but flexible array members must be the last member
    // char footer[8];
};

struct text *texts[NUM_TEXTS] = {NULL};
int buffer_sizes[NUM_TEXTS] = {0};

void backdoor(const char *arg)
{
    // for debugging purposes
    system(arg);
}

void cleanup()
{
    // prevent memory leaks
    int idx;
    for (idx = 0; idx  MAX_BUFFER_SIZE)
    {
        puts("Size too large.");
        exit(EXIT_FAILURE);
    }

    struct text *ptr = malloc(buffer_size + NUM_HEADERFOOTER_BYTES); // account for header + footer data
    if (ptr == NULL)
    {
        puts("malloc error");
        exit(EXIT_FAILURE);
    }

    texts[idx] = ptr;
    buffer_sizes[idx] = buffer_size;

    puts("What content?");
    read(0, ptr->buffer, buffer_size);
    memcpy(ptr->header, "=======\nmessage:", 16);
    long *footer = (long *)&ptr->buffer[buffer_size];
    memcpy(footer, "=======\n", 8);
}

void output()
{
    int idx;
    puts("Which text? (0-9)");
    scanf("%d", &idx);

    unsigned int buffer_size;
    struct text *ptr;

    if (idx >= 0 && idx = 0 && idx buffer), buffer_size);
}

void delete()
{
    int idx;
    puts("Which text? (0-9)");
    scanf("%d", &idx);

    if (idx >= 0 && idx <= 9)
    {
        unsigned int buffer_size = buffer_sizes[idx];
        buffer_sizes[idx] = 0;
        if (buffer_size != 0)
        {
            buffer_sizes[idx] = 0;
        }

        struct text *ptr = texts[idx];
        if (ptr != NULL)
        {
            free(ptr);
            texts[idx] = NULL;
            atexit(cleanup); // free ALL pointers on exit
        }
    }
}

int main()
{
    setbuf(stdout, 0);
    setbuf(stdin, 0);

    const char menu[] = "1. [C]reate\n2. [O]utput\n3. [U]pdate\n4. [D]elete\n5. [E]xit\n";
    char choice;
    while (choice != 'E')
    {
        write(1, menu, sizeof(menu));
        scanf(" %c", &choice);
        switch (choice)
        {
        case 'C':
            create();
            break;
        case 'O':
            output();
            break;
        case 'U':
            update();
            break;
        case 'D':
            delete ();
            break;
        }
    }

    exit(0);
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
// gcc chall.c -o chall

#include 
#include 
#include 
#include 

#define NUM_TEXTS 10
#define NUM_HEADERFOOTER_BYTES 24 // 16 header + 8 footer
#define MAX_BUFFER_SIZE 0x500

struct text
{
    char header[16];
    char buffer[];
    // There are actually 8 more footer bytes here, but flexible array members must be the last member
    // char footer[8];
}; // HINT: the header and footer prevents overwriting heap metadata with the UAF, preventing typical solve

struct text *texts[NUM_TEXTS] = {NULL};
int buffer_sizes[NUM_TEXTS] = {0};

void backdoor(const char *arg)
{
    // for debugging purposes
    system(arg);
}

void cleanup()
{
    // prevent memory leaks
    int idx;
    for (idx = 0; idx  MAX_BUFFER_SIZE)
    {
        puts("Size too large.");
        exit(EXIT_FAILURE);
    }

    struct text *ptr = malloc(buffer_size + NUM_HEADERFOOTER_BYTES); // account for header + footer data
    if (ptr == NULL)
    {
        puts("malloc error");
        exit(EXIT_FAILURE);
    }

    texts[idx] = ptr;
    buffer_sizes[idx] = buffer_size;

    puts("What content?");
    read(0, ptr->buffer, buffer_size); // HINT: prevent tcache poisoning
    memcpy(ptr->header, "=======\nmessage:", 16);
    long *footer = (long *)&ptr->buffer[buffer_size];
    memcpy(footer, "=======\n", 8);
}

void output()
{
    int idx;
    puts("Which text? (0-9)");
    scanf("%d", &idx);

    unsigned int buffer_size; // HINT: allows for stack overlap from create()
    struct text *ptr;         // HINT: same here

    if (idx >= 0 && idx = 0 && idx buffer), buffer_size);
}

void delete()
{
    int idx;
    puts("Which text? (0-9)");
    scanf("%d", &idx);

    if (idx >= 0 && idx <= 9)
    {
        unsigned int buffer_size = buffer_sizes[idx];
        buffer_sizes[idx] = 0;
        if (buffer_size != 0)
        {
            buffer_sizes[idx] = 0;
        }

        struct text *ptr = texts[idx];
        if (ptr != NULL)
        {
            free(ptr);
            texts[idx] = NULL;
            atexit(cleanup); // free ALL pointers on exit
        }
    }
}

int main()
{
    setbuf(stdout, 0);
    setbuf(stdin, 0);

    const char menu[] = "1. [C]reate\n2. [O]utput\n3. [U]pdate\n4. [D]elete\n5. [E]xit\n";
    char choice;
    while (choice != 'E')
    {
        write(1, menu, sizeof(menu));
        scanf(" %c", &choice);
        switch (choice)
        {
        case 'C':
            create();
            break;
        case 'O':
            output();
            break;
        case 'U':
            update();
            break;
        case 'D':
            delete ();
            break;
        }
    }

    exit(0);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/pwn/babySheep/dist/chall.c`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/pwn/babySheep/dist/chall.c
- Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/pwn/babySheep/src/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
