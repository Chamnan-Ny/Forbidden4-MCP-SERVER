# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11448C6FD5F0062E`
> Repository: TJCSec/tjctf-2025-challenges
> Original path: pwn/buggy/chall.c
> Source: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/pwn/buggy/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** Tjctf 2025 Challenges
**Difficulty:** 

## Description

include  include  include  include  define DEBUG true

## Concept

include  include  include  include  define DEBUG true

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  define DEBUG true

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define DEBUG true

int main(int argc, char **argv) {
    char inputBuffer[1024];
    unsigned int balance = 50;
    
    setbuf(stdout, NULL);

    if (DEBUG) {
        printf("%p, %p\n", &inputBuffer, &balance);
    }

    puts("Welcome to TJ Bank!");
    while (true) {
        printf("What would you like to do? (view balance|deposit|withdraw|transfer|exit) ");
        fgets(inputBuffer, 1024, stdin);
        if (strcmp(inputBuffer, "view balance\n") == 0) {
            printf("Your balance is $%u\n", balance);
        } else if (strcmp(inputBuffer, "deposit\n") == 0) {
            printf("Enter amount: ");
            fgets(inputBuffer, 1024, stdin);
            if (DEBUG) {
                printf(inputBuffer);
            }
            int amount = atoi(inputBuffer);
            balance += amount;
            printf("$%u added to account\n", amount);
        } else if (strcmp(inputBuffer, "withdraw\n") == 0) {
            printf("Enter amount: ");
            fgets(inputBuffer, 1024, stdin);
            if (DEBUG) {
                printf(inputBuffer);
            }
            int amount = atoi(inputBuffer);
            if (amount > balance) {
                puts("Balance too low to continue. Aborting.");
                continue;
            }
            balance -= amount;
            printf("$%u removed from account\n", amount);
        } else if (strcmp(inputBuffer, "transfer\n") == 0) {
            printf("Enter account number for transfer: ");
            fgets(inputBuffer, 1024, stdin);
            int accountNumber = atoi(inputBuffer);
            printf("Enter amount: ");
            fgets(inputBuffer, 1024, stdin);
            int amount = atoi(inputBuffer);
            if (amount > balance) {
                puts("Balance too low to continue. Aborting.");
                continue;
            }
            balance -= amount;
            printf("$%u transferred to account number %u\n", amount, accountNumber);
        } else if (strcmp(inputBuffer, "exit\n") == 0) {
            break;
        } else {
            puts("Please enter a valid option");
        }
    }
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TJCSec/tjctf-2025-challenges`
- Path: `pwn/buggy/chall.c`
- Commit: `1dac2f95c76973c01d6931753334cbc63e2aeaef`
- URL: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/pwn/buggy/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
