# wrapper

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3565B37F9D8618C9`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: pwn/lattia-vm-1/build/wrapper.c
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/lattia-vm-1/build/wrapper.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

include  include  include  include  include  define MAX_HEX 257

## Concept

include  include  include  include  include  define MAX_HEX 257

## Objective

Use the documented wrapper script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- wrapper
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  define MAX_HEX 257

**Expected:** The script's inputs and assumptions match the target.

### exploitation: wrapper

Run the documented wrapper script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define MAX_HEX 257

int main(void)
{
    char buf[MAX_HEX + 1];

    puts("Welcome to LattiaVM!");

    printf("Input hex-encoded bytecode (no more than 256 hex chars):\n");
    fflush(stdout);

    if (!fgets(buf, sizeof(buf), stdin))
        return 0;
    buf[strcspn(buf, "\n")] = '\0';

    pid_t pid = fork();
    if (pid == 0)
    {
        freopen("/dev/null", "r", stdin);
        char vm[] = "/app/lattia-vm";
        execl(vm, vm, buf, NULL);
        perror("execl");
        _exit(1);
    }
    waitpid(pid, NULL, 0);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

include  include  include  include  include  define MAX_HEX 513

**Expected:** The script's inputs and assumptions match the target.

### exploitation: wrapper

Run the documented wrapper script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define MAX_HEX 513

int main(void)
{
    char buf[MAX_HEX + 1];

    puts("Welcome to LattiaVM!");

    printf("Input hex-encoded bytecode (no more than 512 hex chars):\n");
    fflush(stdout);

    if (!fgets(buf, sizeof(buf), stdin))
        return 0;
    buf[strcspn(buf, "\n")] = '\0';

    pid_t pid = fork();
    if (pid == 0)
    {
        freopen("/dev/null", "r", stdin);
        char vm[] = "/app/lattia-vm";
        execl(vm, vm, buf, NULL);
        perror("execl");
        _exit(1);
    }
    waitpid(pid, NULL, 0);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `pwn/lattia-vm-1/build/wrapper.c`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/lattia-vm-1/build/wrapper.c
- Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/lattia-vm-2/build/wrapper.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
