# common

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0BB6B696DD8BC348`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Testla/17-看不见的彼方：交换空间/common.c
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Testla/17-看不见的彼方：交换空间/common.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include "common.h" include  include  include  include  include  include

## Concept

include "common.h" include  include  include  include  include  include

## Objective

Use the documented common script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- common
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include "common.h" include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: common

Run the documented common script with challenge-specific values.

```c
#include "common.h"

#include 
#include 
#include 
#include 
#include 
#include 

void send_(int sockfd, const char *path, int size_in_MiB) {
    int fd = open(path, O_RDWR);
    if (fd = 0; --i) {
        // Seek to the position where we want to read
        lseek(fd, i * MiB, SEEK_SET);

        // Read 1 MiB
        ssize_t bytes_read = read(fd, buffer, MiB);
        if (bytes_read != MiB) {
            printf("send_: read returned %lld\n", (long long)bytes_read);
            exit(1);
        }

        // Send the data
        ssize_t total_sent = 0;
        while (total_sent = 0; --i) {
        // Allocate memory for this block
        blocks[i] = malloc(MiB);
        if (!blocks[i]) {
            puts("recv_: malloc failed");
            exit(1);
        }

        // Receive 1 MiB of data
        ssize_t total_received = 0;
        while (total_received = 0) {
        for (int i = 0; i < size_in_MiB; ++i) {
            if (blocks[i]) {
                write(fd, blocks[i], MiB);
                free(blocks[i]);
            }
        }
        close(fd);
    } else {
        puts("recv_: open failed");
        exit(1);
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Testla/17-看不见的彼方：交换空间/common.c`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Testla/17-看不见的彼方：交换空间/common.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
