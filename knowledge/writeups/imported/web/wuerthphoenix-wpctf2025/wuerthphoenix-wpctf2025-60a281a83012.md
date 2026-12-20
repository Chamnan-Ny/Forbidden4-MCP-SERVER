# readflag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E6484EF6FC7F70F`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/web/hard/sql-builder/src/readflag.c
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/web/hard/sql-builder/src/readflag.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

include  include  include  include  include

## Concept

include  include  include  include  include

## Objective

Use the documented readflag script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- readflag
- web_exploitation

## Tools

strings, file

## Phases

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: readflag

Run the documented readflag script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

int main(){
    // print /flag with setuid 0
    setuid(0);
    char random1[10], random2[10];
    char input1[10], input2[10];

    int fd = open("/dev/urandom", O_RDONLY);
    read(fd, random1, sizeof(random1));
    read(fd, random2, sizeof(random2));
    close(fd);

    printf("Generated strings: %s, %s\n", random1, random2);

    printf("Enter first string: ");
    fgets(input1, sizeof(input1), stdin);
    printf("Enter second string: ");
    fgets(input2, sizeof(input2), stdin);

    if (strcmp(input1, random1) != 0 || strcmp(input2, random2) != 0) {
        exit(1);
    }

    FILE *f = fopen("/flag.txt", "r");
    char flag[100];
    fgets(flag, 100, f);
    printf("%s\n", flag);
    fclose(f);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/web/hard/sql-builder/src/readflag.c`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/web/hard/sql-builder/src/readflag.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
