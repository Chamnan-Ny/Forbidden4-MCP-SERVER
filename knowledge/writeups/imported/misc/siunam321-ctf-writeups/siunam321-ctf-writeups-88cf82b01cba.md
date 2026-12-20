# Background

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED7920A6B8EEDDB6`
> Repository: siunam321/CTF-Writeups
> Original path: NahamCon-CTF-2022/Warmups/Crash-Override/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/NahamCon-CTF-2022/Warmups/Crash-Override/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** NahamCon CTF 2022
**Difficulty:** 

## Description

Public nahamcon ctf 2022 write-up for Background.

## Concept

Public nahamcon ctf 2022 write-up for Background.

## Objective

Reproduce the documented solution for Background and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
#include 
#include 
#include 
#include 

void win(int sig) {
    FILE *fp = NULL;
    char *flag = NULL;
    struct stat sbuf;

    if ((fp = fopen("flag.txt", "r")) == NULL) {
        puts("Failed to open the flag. If this is on the challenge server, contact an admin.");
        exit(EXIT_FAILURE);
    }

    if (fstat(fileno(fp), &sbuf)) {
        puts("Failed to get flag.txt file status. If this is on the challenge server, contact an admin.");
        exit(EXIT_FAILURE);
    }

    flag = calloc(sbuf.st_size + 1, sizeof(char));
    if (!flag) {
        puts("Failed to allocate memory.");
        exit(EXIT_FAILURE);
    }

    fread(flag, sizeof(char), sbuf.st_size, fp);
    puts(flag);

    free(flag);

    exit(EXIT_SUCCESS);
}

int main(void) {
    char buffer[2048];

    setbuf(stdin, NULL);
    setbuf(stdout, NULL);

    signal(SIGSEGV, win);

    puts("HACK THE PLANET!!!!!!");
    gets(buffer);

    return 0;
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
char buffer[2048];
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
gets(buffer);
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
if ((fp = fopen("flag.txt", "r")) == NULL) {
    puts("Failed to open the flag. If this is on the challenge server, contact an admin.");
    exit(EXIT_FAILURE);
}
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `NahamCon-CTF-2022/Warmups/Crash-Override/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/NahamCon-CTF-2022/Warmups/Crash-Override/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
