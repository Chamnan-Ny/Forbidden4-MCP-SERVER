# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C59CDBB25A24602`
> Repository: TCP1P/TCP1P-CTF-Special-Crismas-2025
> Original path: Pwn/santasimulator/dist/chall.c
> Source: https://github.com/TCP1P/TCP1P-CTF-Special-Crismas-2025/blob/a059d2a6b10a7f3af450d8bf58046d2d5c3bb017/Pwn/santasimulator/dist/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** TCP 1 P CTF Special Crismas 2025
**Difficulty:** 

## Description

include  include  include  include  define MAX_GIFTS 16

## Concept

include  include  include  include  define MAX_GIFTS 16

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  define MAX_GIFTS 16

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define MAX_GIFTS 16

typedef struct {
    char sender[8];
    char recipient[8];
    char content[16];
} Gift;

Gift *gifts[MAX_GIFTS];

__attribute__((constructor))
void setup() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}

void menu() {
    puts("");
    puts("[1] Make Gift");
    puts("[2] Check Gift");
    puts("[3] Send Gift");
    puts("[4] Exit");
    printf("> ");
}

long read_int() {
    char buf[32];
    if (fgets(buf, sizeof(buf), stdin) == NULL) {
        exit(1);
    }
    return atol(buf);
}

void make_gift() {
    long idx;
    
    printf("Index: ");
    idx = read_int();
    
    if (idx = MAX_GIFTS) {
        puts("Invalid index!");
        return;
    }
    
    if (gifts[idx] != NULL) {
        puts("Slot already in use!");
        return;
    }
    
    gifts[idx] = malloc(sizeof(Gift));
    if (gifts[idx] == NULL) {
        puts("Allocation failed!");
        return;
    }
    
    printf("Sender: ");
    read(0, gifts[idx]->sender, 8);
    
    printf("Recipient: ");
    read(0, gifts[idx]->recipient, 8);
    
    printf("Content: ");
    read(0, gifts[idx]->content, 16);
    
    puts("Created!");
}

void check_gift() {
    long idx;
    
    printf("Index: ");
    idx = read_int();
    
    if (gifts[idx] == NULL) {
        puts("Empty slot!");
        return;
    }
    
    puts("/---------------------------------------\\");
    printf("From: %.8s\n", gifts[idx]->sender);
    printf("To: %.8s\n", gifts[idx]->recipient);
    puts("-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-");
    puts("");
    printf("%.16s\n", gifts[idx]->content);
    puts("");
    puts("\\---------------------------------------/");
}

void send_gift() {
    long idx;
    
    printf("Index: ");
    idx = read_int();
    
    if (gifts[idx] == NULL) {
        puts("Empty slot!");
        return;
    }
    
    free(gifts[idx]);
    gifts[idx] = NULL;
    
    puts("Sent!");
}

int main() {
    puts("/-------------------------------\\");
    puts("-*-*-*-*- Gifts Manager -*-*-*-*-");
    puts("\\-------------------------------/");
    
    for (;;) {
        menu();
        int choice = read_int();
        
        switch (choice) {
            case 1:
                make_gift();
                break;
            case 2:
                check_gift();
                break;
            case 3:
                send_gift();
                break;
            case 4:
                puts("Goodbye!");
                exit(0);
            default:
                puts("Invalid choice!");
        }
    }
    
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TCP1P/TCP1P-CTF-Special-Crismas-2025`
- Path: `Pwn/santasimulator/dist/chall.c`
- Commit: `a059d2a6b10a7f3af450d8bf58046d2d5c3bb017`
- URL: https://github.com/TCP1P/TCP1P-CTF-Special-Crismas-2025/blob/a059d2a6b10a7f3af450d8bf58046d2d5c3bb017/Pwn/santasimulator/dist/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
