# b

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-742566DD34D46E34`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Testla/17-看不见的彼方：交换空间/b.c
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Testla/17-看不见的彼方：交换空间/b.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include "common.h" include  include  include  include  include  define PORT 8080 define BUFFER_SIZE 1024

## Concept

include "common.h" include  include  include  include  include  define PORT 8080 define BUFFER_SIZE 1024

## Objective

Use the documented b script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- b
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include "common.h" include  include  include  include  include  define PORT 8080 define BUFFER_SIZE 1024

**Expected:** The script's inputs and assumptions match the target.

### exploitation: b

Run the documented b script with challenge-specific values.

```c
#include "common.h"

#include 
#include 
#include 
#include 
#include 

#define PORT 8080
#define BUFFER_SIZE 1024

int main() {
    int sock = 0;
    struct sockaddr_in serv_addr;

    puts("1b running");
    sleep(1);
    // return 0;

    // Creating socket
    if ((sock = socket(AF_INET, SOCK_STREAM, 0)) < 0) {
        printf("Socket creation error\n");
        return -1;
    }

    serv_addr.sin_family = AF_INET;
    serv_addr.sin_port = htons(PORT);

    // Convert IPv4 and IPv6 addresses from text to binary form
    if (inet_pton(AF_INET, "127.0.0.1", &serv_addr.sin_addr) <= 0) {
        printf("Invalid address/ Address not supported\n");
        return -1;
    }

    // Connecting to server
    if (connect(sock, (struct sockaddr *)&serv_addr, sizeof(serv_addr)) < 0) {
        printf("Connection failed\n");
        return -1;
    }

    // puts("Connected");
    // send_(sock, "space/file", 128);
    // puts("Sent");
    // recv_(sock, "space/file", 128);
    // recv_(sock, "space/tmp", 128);
    // send_(sock, "space/tmp", 128);
    recv_(sock, "space/file", 128);
    send_(sock, "space/file1", 64);
    send_(sock, "space/file2", 64);

    // Cleaning up
    close(sock);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Testla/17-看不见的彼方：交换空间/b.c`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Testla/17-看不见的彼方：交换空间/b.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
