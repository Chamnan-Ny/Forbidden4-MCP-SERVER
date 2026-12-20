# chal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F33C1542FCCE20EF`
> Repository: infobahnctf/CTF-2025
> Original path: pwn/pwnset/challenge/chal.c
> Source: https://github.com/infobahnctf/CTF-2025/blob/4fd49c2a87ef83fbb19d5eb674b149c99a43122d/pwn/pwnset/challenge/chal.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF 2025
**Difficulty:** 

## Description

include  include  include  include  include  include  include  define MAX_USERS 128

## Concept

include  include  include  include  include  include  include  define MAX_USERS 128

## Objective

Use the documented chal script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chal
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  define MAX_USERS 128

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chal

Run the documented chal script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define MAX_USERS 128

struct User {
    char username[1000];
    long long age;
};

static struct User users[MAX_USERS];
static size_t user_count = 0;

static int age_exists(long long age) {
    for (size_t i = 0; i = MAX_USERS) {
        return;
    }
    strncpy(users[user_count].username, username,
            sizeof(users[user_count].username) - 1);
    users[user_count].username[sizeof(users[user_count].username) - 1] = '\0';
    users[user_count].age = age;
    user_count++;
}

static int find_age_by_username(const char *username, long long *age_out) {
    for (size_t i = 0; i  ");

        if (scanf("%d", &choice) != 1) {
            return 0;
        }

        if (choice == 1) {
            printf("Enter your username: ");
            if (scanf("%999s", username) != 1) {
                return 0;
            }
            printf("Enter your age: ");
            if (scanf("%15s", age_str) != 1) {
                return 0;
            }

            long long age_val;
            if (parse_age(age_str, &age_val) != 0) {
                printf("Invalid age\n");
                continue;
            }

            if (age_exists(age_val)) {
                printf("A user already has this age\n");
            }

            pid_t pid = fork();
            if (pid == -1) {
                perror("fork");
                return 1;
            } else if (pid == 0) {
                execl("./log", "log", "-u", username, "-a", age_str, (char *)NULL);
                perror("execl");
                _exit(1);
            } else {
                int status;
                waitpid(pid, &status, 0);
            }

            add_user(username, age_val);

        } else if (choice == 2) {
            printf("Enter username to look up: ");
            if (scanf("%999s", username) != 1) {
                return 0;
            }
            long long found_age;
            if (find_age_by_username(username, &found_age) == 0) {
                printf("%s is %lld years old\n", username, found_age);
            } else {
                printf("No age found for %s\n", username);
            }

        } else if (choice == 3) {
            return 0;
        } else {
            printf("Invalid choice\n");
        }
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `infobahnctf/CTF-2025`
- Path: `pwn/pwnset/challenge/chal.c`
- Commit: `4fd49c2a87ef83fbb19d5eb674b149c99a43122d`
- URL: https://github.com/infobahnctf/CTF-2025/blob/4fd49c2a87ef83fbb19d5eb674b149c99a43122d/pwn/pwnset/challenge/chal.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
