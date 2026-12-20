# mind games

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDAA09B2EB05C58A`
> Repository: nobodyisnobody/write-ups
> Original path: GDG.Algiers.CTF.2022/pwn/Mind.Games/mind-games.c
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/GDG.Algiers.CTF.2022/pwn/Mind.Games/mind-games.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** GDG.Algiers.CTF.2022
**Difficulty:** 

## Description

include  include  include  include  define BUF_SIZE 32

## Concept

include  include  include  include  define BUF_SIZE 32

## Objective

Use the documented mind games script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- mind games
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  define BUF_SIZE 32

**Expected:** The script's inputs and assumptions match the target.

### exploitation: mind games

Run the documented mind games script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define BUF_SIZE 32

void flag(void);

void disable_buffering(void);

void flag(void) {
    FILE* file;
    int c = 0;

    file = fopen("flag.txt", "r");

    if (NULL == file) {
        fprintf(stderr, "Cannot open flag.txt");
        exit(EXIT_FAILURE);
    } else {
        while (1) {
            c = fgetc(file);
            if (c == EOF)
                break;
            putchar(c);
        }
        fclose(file);
    }

    return;
}

int main(int argc, char *argv[])
{
    char input[BUF_SIZE] = { '\0' };
    int randnum, guess;

    disable_buffering();

    srand(time(NULL));

    printf("You think you can read my mind? ");
    scanf("%s", input);
    guess = atoi(input);
    randnum = rand();

    if (guess == randnum) {
        flag();
    } else {
        puts("That's what I thought.");
        exit(EXIT_FAILURE);
    }

    return EXIT_SUCCESS;
}

void disable_buffering(void)
{
    setbuf(stdin, NULL);
    setbuf(stdout, NULL);
    setbuf(stderr, NULL);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `GDG.Algiers.CTF.2022/pwn/Mind.Games/mind-games.c`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/GDG.Algiers.CTF.2022/pwn/Mind.Games/mind-games.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
