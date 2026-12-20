# hall of fame

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-568BF561F7AE9572`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: pwn/hall_of_fame/service/hall_of_fame.c
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/pwn/hall_of_fame/service/hall_of_fame.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

Revised Challenge Created by Louis (L0j0) from baby_hof

## Concept

Revised Challenge Created by Louis (L0j0) from baby_hof

## Objective

Use the documented hall of fame script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- hall of fame
- binary_exploitation

## Phases

### analysis: Review the documented script

Revised Challenge Created by Louis (L0j0) from baby_hof

**Expected:** The script's inputs and assumptions match the target.

### exploitation: hall of fame

Run the documented hall of fame script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

/*
  Revised Challenge Created by Louis (L0j0) from baby_hof
*/

void setup_IO() {
  setvbuf(stdin, NULL, _IONBF, 0);
  setvbuf(stdout, NULL, _IONBF, 0);
  setvbuf(stderr, NULL, _IONBF, 0);
}

int print_statements(int counter) {
  printf("Welcome to the Hall of Fame!\n\n");
  printf("Number of Hall Of Famers: %d\n", counter);
  printf("What brings you in here?\n\n");
  printf("1) Add Hall of Famer\n2) View Position\n3) Exit\n");
  return 0;
}

int main() {
  int counter = 0;
  void* heap_pointer = sbrk(0);
  setup_IO();

  while (1) {
    print_statements(counter);
    printf("Choose> ");
    fflush(stdout);
    char option[3];
    if (fgets(option, 3, stdin)) {
	fflush(stdin);
	option[strcspn(option, "\n")] = 0;
    } else {
        continue;
    }
    int o = atoi(option);

    switch (o) {
        case 1: {
            printf("\nHow many points did this person score? > ");
	    fflush(stdout);
            char score[64];
            if (fgets(score, 64, stdin)) {
	       fflush(stdin);
               score[strcspn(score, "\n")] = 0;
            } else {
               break;
            }
            long unsigned size;
            char* pty;
            size = strtol(score, &pty, 10);
            char *ptr = malloc(size);
            char * chunk;
            chunk = ptr;
            printf("\nWho is this Hall of Famer > ");
	    fflush(stdout);
            char word[100];
            fgets(word, 100, stdin);
	    fflush(stdin);
            memcpy(chunk, word, 100);
            heap_pointer = ptr;
            counter++;
            break;
        }

        case 2:
            printf("\nThe position of latest addition is at %p\n", heap_pointer);
            printf("The position of PUTS is at %p\n", puts);
            break;

        case 3:
            printf("Exiting software...\n");
            return 0;

        default:
            printf("No choice Given!\n");
            break;
    }

  }

  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `pwn/hall_of_fame/service/hall_of_fame.c`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/pwn/hall_of_fame/service/hall_of_fame.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
