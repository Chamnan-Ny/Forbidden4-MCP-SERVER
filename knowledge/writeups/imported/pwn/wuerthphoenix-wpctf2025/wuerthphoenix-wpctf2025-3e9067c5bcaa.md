# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8A782408C4D9B5B`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/pwn/easy/system_information/src/main.c
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/pwn/easy/system_information/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

include  include  include  include "info.h"

## Concept

include  include  include  include "info.h"

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include "info.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 

#include "info.h"

void print_help_message() {
    printf("Available commands:\n");
    printf("  ?          - Show this help message\n");
    printf("  exit       - Exit the prompt\n");
    printf("  info       - Display system information\n");
    printf("  flag  - Show flag, if the password matches\n");
}

void print_system_info_help_message() {
    printf("Usage: info \n");
    printf("Options:\n");
    printf("  cpu     - Show CPU information\n");
    printf("  memory  - Show memory information\n");
    printf("  disk    - Show disk information\n");
}

typedef struct {
    const char* name;
    void (*func)(char* arg);
} info_dispatch_t;

void print_system_info(char* info_command) {
    info_dispatch_t info_commands[] = {
        {"cpu", print_cpu_info},
        {"memory", print_mem_info},
        {"disk", print_disk_stats},
        {NULL, NULL}
    };

    for (int i = 0; info_commands[i].name != NULL; i++) {
        size_t name_len = strlen(info_commands[i].name);
        if (strncmp(info_command, info_commands[i].name, name_len) != 0) {
            continue;
        }

        char* arg = NULL;
        if (strlen(info_command) > name_len + 1) {
            arg = info_command + name_len + 1;
        }
        info_commands[i].func(arg);
        return;
    }

    printf("Unknown info command: %s\n", info_command);
}

void print_flag(const char* pwd) {
    const char* correct_pwd = PASSWORD;
    if (strcmp(pwd, correct_pwd) == 0) {
        printf("Congratulations! Here is your flag: %s\n", FLAG);
    } else {
        printf("Incorrect password. '");
        printf(pwd);
        printf("' Access denied.\n");
    }
}

int process_command(const char *command) {
    if (strcmp(command, "exit") == 0) {
        printf("Exiting the system information prompt. Goodbye!\n");
        return 0;
    } else if (strcmp(command, "?") == 0) {
        print_help_message();
    } else if (strncmp(command, "info", 4) == 0) {
        if (strlen(command) > 5) {
            print_system_info((char *)(command + 5));
        } else {
            print_system_info_help_message();
        }
    } else if (strncmp(command, "flag", 4) == 0) {
        if (strlen(command) > 5) {
            print_flag(command + 5);
        } else {
            printf("Usage: flag \n");
        }
    } else {
        printf("Unknown command:");
        printf(command);
        printf("\n");
    }
    return 1;
}

void repl() {
    char input_buffer[64];
    while (1) {
        printf("> ");
        fflush(stdout);

        if (fgets(input_buffer, sizeof(input_buffer), stdin) == NULL) {
            break;
        }
        // Remove newline character
        input_buffer[strcspn(input_buffer, "\n")] = 0;

        if (strlen(input_buffer) == 0) {
            continue;
        }

        if (process_command(input_buffer) == 0) {
            break;
        }
    }
}

int main(void) {
    printf("Welcome to your system information prompt!\n");
    printf("Type '?' for help or 'exit' to quit.\n");
    printf("Please enter your command:\n");
    repl();
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/pwn/easy/system_information/src/main.c`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/pwn/easy/system_information/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
