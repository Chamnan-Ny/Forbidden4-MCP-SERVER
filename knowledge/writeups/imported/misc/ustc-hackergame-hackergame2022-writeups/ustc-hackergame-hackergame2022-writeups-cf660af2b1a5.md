# q1 open and read

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FEEECC2130BB0754`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/GalaxySnail/src/q14_杯窗鹅影/q1_open_and_read.c
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/GalaxySnail/src/q14_杯窗鹅影/q1_open_and_read.c
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  define O_RDONLY  0 define O_WRONLY  1 define O_RDWR    2 define SYS_read   0

## Concept

include  include  define O_RDONLY  0 define O_WRONLY  1 define O_RDWR    2 define SYS_read   0

## Objective

Use the documented q1 open and read script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- q1 open and read
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  define O_RDONLY  0 define O_WRONLY  1 define O_RDWR    2 define SYS_read   0

**Expected:** The script's inputs and assumptions match the target.

### exploitation: q1 open and read

Run the documented q1 open and read script with challenge-specific values.

```c
#include 
#include 

// https://github.com/bminor/musl/blob/master/arch/x86_64/syscall_arch.h
static inline int64_t __syscall2(int64_t n, int64_t a1, int64_t a2)
{
    int64_t ret;
    __asm__ volatile ("syscall" : "=a"(ret) : "a"(n), "D"(a1), "S"(a2)
                      : "rcx", "r11", "memory");
    return ret;
}

static inline int64_t __syscall3(int64_t n, int64_t a1, int64_t a2, int64_t a3)
{
    int64_t ret;
    __asm__ volatile ("syscall" : "=a"(ret) : "a"(n), "D"(a1), "S"(a2),
                      "d"(a3) : "rcx", "r11", "memory");
    return ret;
}

// https://github.com/bminor/musl/blob/master/include/fcntl.h
#define O_RDONLY  0
#define O_WRONLY  1
#define O_RDWR    2

// https://github.com/bminor/musl/blob/master/arch/x86_64/bits/syscall.h.in
#define SYS_read   0
#define SYS_write  1
#define SYS_open   2

int open(const char *filename, int flags)
{
    return (int)__syscall2(SYS_open, (int64_t)filename, flags);
}

ssize_t read(int fd, void *buf, size_t count)
{
    return (ssize_t)__syscall3(SYS_read, fd, (int64_t)buf, count);
}

int main(void)
{
    int fd = open("/flag1", O_RDONLY);
    if (fd < 0) {
        fprintf(stderr, "open: %d\n", fd);
        return 1;
    }

    char buf[4096];
    ssize_t length;
    if ((length = read(fd, buf, 4096)) < 0) {
        fprintf(stderr, "read: %zd\n", length);
        return 1;
    }
    buf[length] = '\0';

    printf("flag1: %s\n", buf);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/GalaxySnail/src/q14_杯窗鹅影/q1_open_and_read.c`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/GalaxySnail/src/q14_杯窗鹅影/q1_open_and_read.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
