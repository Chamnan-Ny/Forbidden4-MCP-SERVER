# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D49EB0AA8B0F63DA`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: rev/ghost_in_the_machine/solution/vm_src/src/main.c
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/rev/ghost_in_the_machine/solution/vm_src/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

include "vm.h" include "microcode.h" include  include  include  include  include  include  include

## Concept

include "vm.h" include "microcode.h" include  include  include  include  include  include  include

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

include "vm.h" include "microcode.h" include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include "vm.h"
#include "microcode.h"
#include 
#include 
#include 
#include 
#include 
#include 
#include 

void load_program(VM* vm, const char* filename) {
    FILE* file = fopen(filename, "rb");
    if (file == NULL) {
        perror("Error opening program file");
        exit(EXIT_FAILURE);
    }

    fseek(file, 0, SEEK_END);
    long program_size = ftell(file);
    fseek(file, 0, SEEK_SET);

    if(program_size > (RAM_SIZE - BASE)) {
        fprintf(stderr, "ERROR: program file too large\n");
        fclose(file);
        exit(EXIT_FAILURE);
    }

    uint8_t* ram_program_start = (uint8_t*)vm->ram_memory + BASE;

    size_t bytes_read = fread(ram_program_start, 1, program_size, file);

    if(bytes_read != program_size) {
        if (ferror(file)) {
            perror("Error reading program file");
        }
        fclose(file);
        exit(EXIT_FAILURE);
    }
    printf("Loaded %zu instructions from %s.\n", bytes_read, filename);

    fclose(file);
}

int main(int argc, char** argv) {
    if (argc \n", argv[0]);
        return EXIT_FAILURE;
    }

    VM* vm = create_vm();

    load_program(vm, argv[1]);

    run_vm(vm);

    destroy_vm(vm);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `rev/ghost_in_the_machine/solution/vm_src/src/main.c`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/rev/ghost_in_the_machine/solution/vm_src/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
