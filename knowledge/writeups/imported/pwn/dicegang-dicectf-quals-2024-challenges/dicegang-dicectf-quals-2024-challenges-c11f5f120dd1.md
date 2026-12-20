# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-97A0B19BF24DDA5D`
> Repository: dicegang/dicectf-quals-2024-challenges
> Original path: pwn/baby-talk/bin/chall.c
> Source: https://github.com/dicegang/dicectf-quals-2024-challenges/blob/d7f5441edb95f3a98cb49e61b1a608938dacb2a0/pwn/baby-talk/bin/chall.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2024 Challenges
**Difficulty:** 

## Description

include  include  include  include  define MAX_SIZE 0x1000 define ARR_SIZE 16

## Concept

include  include  include  include  define MAX_SIZE 0x1000 define ARR_SIZE 16

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  define MAX_SIZE 0x1000 define ARR_SIZE 16

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define MAX_SIZE 0x1000
#define ARR_SIZE 16

char *strs[ARR_SIZE];

void print_menu(void) {
    puts("1. str\n"
         "2. tok\n"
         "3. del\n"
         "4. exit\n");
}

unsigned long get_num(void) {
    char buf[16];
    read(STDIN_FILENO, buf, sizeof(buf));
    return strtoul(buf, NULL, 10);
}

int get_empty(void) {
    for (int i = 0; i  MAX_SIZE) {
        puts("too big!");
        return;
    }
    strs[idx] = malloc(size);
    if (strs[idx] == NULL) {
        puts("no mem!");
        return;
    }
    printf("str? ");
    read(STDIN_FILENO, strs[idx], size);
    printf("stored at %d!\n", idx);
}

void do_tok(void) {
    printf("idx? ");
    unsigned long idx = get_num();
    if (idx >= ARR_SIZE) {
        puts("too big!");
        return;
    }
    char *str = strs[idx];
    if (str == NULL) {
        puts("empty!");
        return;
    }
    printf("delim? ");
    char delim[2];
    read(STDIN_FILENO, delim, sizeof(delim));
    delim[1] = '\0';
    for (char *tok = strtok(str, delim); tok != NULL; tok = strtok(NULL, delim)) {
        puts(tok);
    }
}

void do_del(void) {
    printf("idx? ");
    unsigned long idx = get_num();
    if (idx >= ARR_SIZE) {
        puts("too big!");
        return;
    }
    char *str = strs[idx];
    if (str == NULL) {
        puts("empty!");
        return;
    }
    free(str);
    strs[idx] = NULL;
}

int main(void) {
    setbuf(stdout, NULL);

    while (1) {
        print_menu();
        printf("> ");
        unsigned long choice = get_num();
        switch (choice) {
            case 1:
                do_str();
                break;
            case 2:
                do_tok();
                break;
            case 3:
                do_del();
                break;
            case 4:
                return 0;
            default:
                puts("??");
                break;
        }
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2024-challenges`
- Path: `pwn/baby-talk/bin/chall.c`
- Commit: `d7f5441edb95f3a98cb49e61b1a608938dacb2a0`
- URL: https://github.com/dicegang/dicectf-quals-2024-challenges/blob/d7f5441edb95f3a98cb49e61b1a608938dacb2a0/pwn/baby-talk/bin/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
