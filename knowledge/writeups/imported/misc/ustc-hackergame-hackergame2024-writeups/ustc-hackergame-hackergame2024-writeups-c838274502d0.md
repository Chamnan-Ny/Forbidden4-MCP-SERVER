# a

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-502706CA7C37631A`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Testla/17-看不见的彼方：交换空间/a.c
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Testla/17-看不见的彼方：交换空间/a.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include "common.h" include  include  include  include  include

## Concept

include "common.h" include  include  include  include  include

## Objective

Use the documented a script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- a
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include "common.h" include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: a

Run the documented a script with challenge-specific values.

```c
#include "common.h"

#include 
#include 
#include 
#include 
#include 

int main() {
    int server_fd, new_socket;
    struct sockaddr_in address;
    int opt = 1;
    int addrlen = sizeof(address);

    // Creating socket file descriptor
    if ((server_fd = socket(AF_INET, SOCK_STREAM, 0)) == 0) {
        perror("socket failed");
        exit(EXIT_FAILURE);
    }

    // Attaching socket to the port
    if (setsockopt(server_fd, SOL_SOCKET, SO_REUSEADDR, &opt, sizeof(opt))) {
        perror("setsockopt");
        exit(EXIT_FAILURE);
    }

    address.sin_family = AF_INET;
    address.sin_addr.s_addr = INADDR_ANY;
    address.sin_port = htons(PORT);

    // Binding the socket
    if (bind(server_fd, (struct sockaddr *)&address, sizeof(address)) < 0) {
        perror("bind failed");
        exit(EXIT_FAILURE);
    }

    // Listening for connections
    if (listen(server_fd, 3) < 0) {
        perror("listen");
        exit(EXIT_FAILURE);
    }

    printf("Server listening on port %d\n", PORT);

    // Accepting a connection
    if ((new_socket = accept(server_fd, (struct sockaddr *)&address, (socklen_t*)&addrlen)) < 0) {
        perror("accept");
        exit(EXIT_FAILURE);
    }

    // puts("Received connection");
    // recv_(new_socket, "space/tmp", 128);
    // puts("Received file");
    // send_(new_socket, "space/file", 128);
    // send_(new_socket, "space/tmp", 128);
    // recv_(new_socket, "space/file", 128);
    // sync();
    // if (rename("space/tmp", "space/file")) {
    //     perror("rename");
    //     exit(EXIT_FAILURE);
    // }
    // rename: Operation not permitted
    // <REDACTED_FLAG>
    send_(new_socket, "space/file", 128);
    recv_(new_socket, "space/file1", 64);
    recv_(new_socket, "space/file2", 64);
    // <REDACTED_FLAG>

    // Cleaning up
    close(new_socket);
    close(server_fd);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Testla/17-看不见的彼方：交换空间/a.c`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Testla/17-看不见的彼方：交换空间/a.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
