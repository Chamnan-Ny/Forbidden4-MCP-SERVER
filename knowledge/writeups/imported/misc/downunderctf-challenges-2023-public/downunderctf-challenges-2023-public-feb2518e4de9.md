# downunderflow

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F26F81604D932E8`
> Repository: downunderctf/Challenges_2023_Public
> Original path: beginner/downunderflow/publish/downunderflow.c
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/beginner/downunderflow/publish/downunderflow.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

include  include  include  define USERNAME_LEN 6 define NUM_USERS 8

## Concept

include  include  include  define USERNAME_LEN 6 define NUM_USERS 8

## Objective

Use the documented downunderflow script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- downunderflow
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  define USERNAME_LEN 6 define NUM_USERS 8

**Expected:** The script's inputs and assumptions match the target.

### exploitation: downunderflow

Run the documented downunderflow script with challenge-specific values.

```c
#include 
#include 
#include 

#define USERNAME_LEN 6
#define NUM_USERS 8
char logins[NUM_USERS][USERNAME_LEN] = { "user0", "user1", "user2", "user3", "user4", "user5", "user6", "admin" };

void init() {
    setvbuf(stdout, 0, 2, 0);
    setvbuf(stdin, 0, 2, 0);
}

int read_int_lower_than(int bound) {
    int x;
    scanf("%d", &x);
    if(x >= bound) {
        puts("Invalid input!");
        exit(1);
    }
    return x;
}

int main() {
    init();

    printf("Select user to log in as: ");
    unsigned short idx = read_int_lower_than(NUM_USERS - 1);
    printf("Logging in as %s\n", logins[idx]);
    if(strncmp(logins[idx], "admin", 5) == 0) {
        puts("Welcome admin.");
        system("/bin/sh");
    } else {
        system("/bin/date");
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `beginner/downunderflow/publish/downunderflow.c`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/beginner/downunderflow/publish/downunderflow.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
