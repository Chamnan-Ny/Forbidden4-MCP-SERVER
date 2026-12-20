# utils

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-98A7261664170C26`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/pwn/medium/pwnlemetry/src/utils.c
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/pwn/medium/pwnlemetry/src/utils.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

* Connect to host:port, return socket fd or -1 on error

## Concept

* Connect to host:port, return socket fd or -1 on error

## Objective

Use the documented utils script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- utils
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

* Connect to host:port, return socket fd or -1 on error

**Expected:** The script's inputs and assumptions match the target.

### exploitation: utils

Run the documented utils script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

/*
 * Connect to host:port, return socket fd or -1 on error
 */
int connect_to(const char *host, uint16_t port) {
  int sock = socket(AF_INET, SOCK_STREAM, 0);
  if (sock 0), 0 on EOF, -1 on
 * error. The newline is replaced with null-terminator.
 */
ssize_t readline_fd(int fd, char *buf, size_t bufsize) {
  size_t pos = 0;
  while (pos + 1  32)
    len = 32;
  uint8_t tmp[32] = {0};
  FILE *ur = fopen("/dev/urandom", "rb");
  if (ur) {
    int r = fread(tmp, 1, len, ur);
    if (r != (int)len) {
      fprintf(stderr, "fread /dev/urandom failed\n");
      exit(1);
    }
    fclose(ur);
  } else {
    srand(time(NULL) ^ getpid());
    for (size_t i = 0; i < len; ++i)
      tmp[i] = rand() & 0xff;
  }
  for (size_t i = 0; i < len; ++i) {
    sprintf(outbuf + i * 2, "%02x", tmp[i]);
  }
  outbuf[len * 2] = '\0';
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/pwn/medium/pwnlemetry/src/utils.c`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/pwn/medium/pwnlemetry/src/utils.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
