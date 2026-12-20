# calculator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45446DED4916355B`
> Repository: unswsecsoc/2025-k17-ctf
> Original path: misc/ladiesfirst/challenge/src/calculator.c
> Source: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/misc/ladiesfirst/challenge/src/calculator.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2025 K 17 CTF
**Difficulty:** 

## Description

include  include  include  include  define NAMES_COUNT (sizeof(names) / sizeof(names[0]))

## Concept

include  include  include  include  define NAMES_COUNT (sizeof(names) / sizeof(names[0]))

## Objective

Use the documented calculator script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- calculator
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  define NAMES_COUNT (sizeof(names) / sizeof(names[0]))

**Expected:** The script's inputs and assumptions match the target.

### exploitation: calculator

Run the documented calculator script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

const char *names[] = {
    "Alice", "Sophia", "Emma", "Olivia", "Isabella",
    "Mia", "Charlotte", "Amelia", "Harper", "Evelyn"
};
#define NAMES_COUNT (sizeof(names) / sizeof(names[0]))

void append_name(const char *var) {
    char *val = getenv(var);
    if (!val) {
        printf("%s not set\n", var);
        return;
    }

    const char *name = names[rand() % NAMES_COUNT];

    size_t newlen = strlen(val) + 1 + strlen(name) + 1;
    char *newval = malloc(newlen);
    if (!newval) {
        perror("malloc");
        exit(1);
    }

    snprintf(newval, newlen, "%s_%s", name, val);
    setenv(var, newval, 1);

    printf("%s\n", getenv(var));
    free(newval);
}

int main() {
    srand(time(NULL));

    append_name("v1");
    append_name("v2");
    append_name("v3");

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `unswsecsoc/2025-k17-ctf`
- Path: `misc/ladiesfirst/challenge/src/calculator.c`
- Commit: `87a8b7fa3a11676233f64ab30f1a040f182fcebc`
- URL: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/misc/ladiesfirst/challenge/src/calculator.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
