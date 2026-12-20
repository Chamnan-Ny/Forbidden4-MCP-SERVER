# build

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B79DAA5A8C4038B4`
> Repository: ufsit/SwampCTF-2025-Challenges
> Original path: pwn/Notecard/build/main.c
> Source: https://github.com/ufsit/SwampCTF-2025-Challenges/blob/c279baf433ddc9ebf417d5e086603aceba5b19b7/pwn/Notecard/build/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** SwampCTF 2025 Challenges
**Difficulty:** 

## Description

if((char)size < 40 && index <= 5) {
        write(STDOUT_FILENO, heap_pool[index], (char)size);

    } else {
        puts("Invalid read size");
    }

## Concept

if((char)size < 40 && index <= 5) {
        write(STDOUT_FILENO, heap_pool[index], (char)size);

    } else {
        puts("Invalid read size");
    }

## Objective

Use the documented build script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- build
- binary_exploitation

## Phases

### analysis: Review the documented script

if((char)size < 40 && index <= 5) {
        write(STDOUT_FILENO, heap_pool[index], (char)size);

    } else {
        puts("Invalid read size");
    }

**Expected:** The script's inputs and assumptions match the target.

### exploitation: build

Run the documented build script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

// Function pointer leak from the stack using printf, use write to write to a buffer without an null ptr

// populate pool
// give some way to overwrite the pointers in the pool

typedef int (*Operation)(void*);
char temp;

uintptr_t** generate_pool(){
    uintptr_t pool[5];

    for(int i = 0; i  4) {
        printf("You are using the free version of Note and only have 5 note cards!\n");
        return;
    }

    puts((char *)(heap_pool[index]));

    /*if((char)size  4) {
        printf("You are using the free version of Note and only have 5 note cards!\n");
        return;
    }

    //fgets((char *)(heap_pool[index]), 40, STDIN_FILENO);
    read(STDIN_FILENO,(char *)(heap_pool[index]), 40);
    //gets((char *)(heap_pool[index]));
}

void main_loop(uintptr_t** heap_pool) {
    //Operation funcs[3] = {(Operation) exit, (Operation) heap_read, (Operation) heap_write};
    //char name[24] = {0};

    /*
    Operation *funcs;
    char name[24 + sizeof(Operation) * 3] = {0};
    funcs = (Operation*)(name + 24);
    funcs[0] = (Operation)(exit);
    funcs[1] = (Operation)(heap_read);
    funcs[2] = (Operation)(heap_write);
    */

    char name[24 + sizeof(Operation) * 3] = {0};

    unsigned int choice;

    char name_loop = 'y';

    while(name_loop != 'n') {
        puts("Please enter your name:");
        //read(STDIN_FILENO, name, 33);
        gets(name);

        printf("Your name is ");
        puts(name);
        printf("\nChange it? (y/n)?\n", name);
        scanf("%c", &name_loop);
        scanf("%c", &temp);
    }

    //*(strchr(name, '\n')) = 0;

    ((Operation*)(name + 24))[0] = (Operation)(exit_internal);
    ((Operation*)(name + 24))[1] = (Operation)(heap_read);
    ((Operation*)(name + 24))[2] = (Operation)(heap_write);

    printf("Hello %s!\n", name);

    while(1) {
        printf("0 - exit\n"
             "1 - read\n"
             "2 - write\n"
             "> \n");

        scanf("%d", &choice);
        scanf("%c", &temp);

        choice = 3 & choice;

        switch (choice) {
            case 0:
                printf("Goodbye ");
                puts(name);
                //fptr = funcs[0];
                (*((Operation*)(name + 24))[0])(EXIT_SUCCESS);
                break;
            case 1:
                (*((Operation*)(name + 24))[1])((void*)heap_pool);
                break;
            case 2:
                (*((Operation*)(name + 24))[2])((void*)heap_pool);
                break;
            default:
                break;
        }

    }
}

int main(void) {
    setbuf(stdin, NULL);
    setbuf(stdout, NULL);

    printf("Welcome to Note! Your one stop shop for all notecard needs!\n");

    uintptr_t** heap_pool = generate_pool();

    main_loop(heap_pool);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ufsit/SwampCTF-2025-Challenges`
- Path: `pwn/Notecard/build/main.c`
- Commit: `c279baf433ddc9ebf417d5e086603aceba5b19b7`
- URL: https://github.com/ufsit/SwampCTF-2025-Challenges/blob/c279baf433ddc9ebf417d5e086603aceba5b19b7/pwn/Notecard/build/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
