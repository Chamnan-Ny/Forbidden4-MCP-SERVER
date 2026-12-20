# gradeViewer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-096F79ED81D8EBFA`
> Repository: TJCSec/tjctf-2025-challenges
> Original path: pwn/extra-credit/gradeViewer.c
> Source: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/pwn/extra-credit/gradeViewer.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Tjctf 2025 Challenges
**Difficulty:** 

## Description

include  include  include  include  include  define MAX_LEN 32 define FLAG_FILE "./flag.txt" define FLAG_SIZE 256

## Concept

include  include  include  include  include  define MAX_LEN 32 define FLAG_FILE "./flag.txt" define FLAG_SIZE 256

## Objective

Use the documented gradeViewer script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- gradeViewer
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  define MAX_LEN 32 define FLAG_FILE "./flag.txt" define FLAG_SIZE 256

**Expected:** The script's inputs and assumptions match the target.

### exploitation: gradeViewer

Run the documented gradeViewer script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define MAX_LEN 32
#define FLAG_FILE "./flag.txt"
#define FLAG_SIZE 256

const char *SECRET = <REDACTED_SECRET>";

void changeGrade() {
    char buf[FLAG_SIZE];
    memset(buf, 0, FLAG_SIZE);
    FILE *f = fopen(FLAG_FILE, "r");
    if (f == NULL) {
        printf("Missing flag file. \n");
    } else {
        fgets(buf, FLAG_SIZE, f);
        printf("\n");
        printf("Whose grade would you like to change?");
        printf("\n");
        write(STDOUT_FILENO, buf, strlen(buf));
        printf("\n");
    }
    exit(0);
}

void accessMemory() {
    struct timespec ts = {.tv_sec = 0, .tv_nsec = 5000000};
    nanosleep(&ts, NULL);
}

void authenticateTeacher() {
    char input[MAX_LEN];
    printf("\n[TEACHER VIEW] Enter your password [a-z, 0-9]:");
    scanf("%31s", input);

    for (int i = 0; i  10) {
        printf("Invalid student ID.\n");
        int ch;
        while ((ch = getchar()) != '\n' && ch != EOF);
        exit(0);
    }
    
    showGrade(id);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TJCSec/tjctf-2025-challenges`
- Path: `pwn/extra-credit/gradeViewer.c`
- Commit: `1dac2f95c76973c01d6931753334cbc63e2aeaef`
- URL: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/pwn/extra-credit/gradeViewer.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
