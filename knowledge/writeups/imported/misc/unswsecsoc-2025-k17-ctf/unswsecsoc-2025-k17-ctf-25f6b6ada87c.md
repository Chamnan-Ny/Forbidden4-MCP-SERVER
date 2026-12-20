# processor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-753FD2F780F73A33`
> Repository: unswsecsoc/2025-k17-ctf
> Original path: misc/ladiesfirst/challenge/src/processor.c
> Source: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/misc/ladiesfirst/challenge/src/processor.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2025 K 17 CTF
**Difficulty:** 

## Description

include  include  include  include  include  define FILENAME "/tmp/config" define MAX_FILE_SIZE 16 * 1024 include  include  include

## Concept

include  include  include  include  include  define FILENAME "/tmp/config" define MAX_FILE_SIZE 16 * 1024 include  include  include

## Objective

Use the documented processor script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- processor
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  define FILENAME "/tmp/config" define MAX_FILE_SIZE 16 * 1024 include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: processor

Run the documented processor script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define FILENAME "/tmp/config"
#define MAX_FILE_SIZE 16 * 1024

#include 
#include 
#include 

void receive_file() {
    FILE *f = fopen(FILENAME, "wb");
    if (!f) {
        perror("fopen");
        exit(1);
    }

    char buf[4096];
    size_t total = 0;
    size_t n;

    while ((n = fread(buf, 1, sizeof(buf), stdin)) > 0) {
        total += n;
        if (total > MAX_FILE_SIZE) {
            fwrite(buf, 1, n - (total - MAX_FILE_SIZE), f);
            break;
        }
        fwrite(buf, 1, n, f);
    }

    fclose(f);
}

char **get_config_envp() {
    FILE *f = fopen(FILENAME, "rb");
    if (!f) {
        perror("fopen");
        exit(1);
    }

    size_t cap = 32;
    size_t count = 0;
    char **envp = malloc(cap * sizeof(char *));
    if (!envp) {
        perror("malloc");
        exit(1);
    }

    char line[4096];
    while (fgets(line, sizeof(line), f)) {
        char *eq = strstr(line, " = ");
        if (!eq) continue;

        char *newline = strchr(line, '\n');
        if (newline) *newline = '\0';

        *eq = '\0';
        char *var = line;
        char *val = eq + 3;

        size_t len = strlen(var) + 1 + strlen(val) + 1;
        char *entry = malloc(len);
        if (!entry) {
            perror("malloc");
            exit(1);
        }
        snprintf(entry, len, "%s=%s", var, val);

        if (count + 1 >= cap) {
            cap *= 2;
            envp = realloc(envp, cap * sizeof(char *));
            if (!envp) {
                perror("realloc");
                exit(1);
            }
        }

        envp[count++] = entry;
    }
    fclose(f);

    envp[count] = NULL;
    return envp;
}

int main() {
    printf("Welcome to our service! Give us some variables and we will ladify them!\n");
    receive_file();
    char **envp = get_config_envp();

    printf("Calculating new values...\n");

    char *argv[] = {"./calc", NULL};
    execve("./calculator", argv, envp);
    perror("execve");
    exit(1);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `unswsecsoc/2025-k17-ctf`
- Path: `misc/ladiesfirst/challenge/src/processor.c`
- Commit: `87a8b7fa3a11676233f64ab30f1a040f182fcebc`
- URL: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/misc/ladiesfirst/challenge/src/processor.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
