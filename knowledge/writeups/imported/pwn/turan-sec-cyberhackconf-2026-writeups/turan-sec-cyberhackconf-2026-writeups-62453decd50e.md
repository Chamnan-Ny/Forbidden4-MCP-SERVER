# ret2win

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D41E6FFEFDAF230B`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: pwn/greetbot/src/ret2win.c
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/pwn/greetbot/src/ret2win.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  include  include  include

## Concept

include  include  include  include  include

## Objective

Use the documented ret2win script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- ret2win
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: ret2win

Run the documented ret2win script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

void win() {
    char buf[64];
    int fd = open("flag.txt", O_RDONLY);
    if (fd  0) buf[n] = '\0';
    close(fd);
    write(1, "You got it! Flag: ", 18);
    write(1, buf, n > 0 ? n : 0);
    write(1, "\n", 1);
    exit(0);
}

void vuln() {
    char buf[64];
    write(1, "Enter your name: ", 17);
    read(0, buf, 256);
    write(1, "Hello, ", 7);
    write(1, buf, strlen(buf));
}

int main() {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin,  NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);

    write(1, "=== GreetBot v1.0 ===\n", 22);
    write(1, "A simple greeter service.\n", 26);
    vuln();
    write(1, "\nGoodbye!\n", 10);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `pwn/greetbot/src/ret2win.c`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/pwn/greetbot/src/ret2win.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
