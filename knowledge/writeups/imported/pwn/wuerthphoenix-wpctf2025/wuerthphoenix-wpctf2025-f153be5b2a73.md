# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D8C8672FCC21FCA`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/pwn/hard/wpctftpd/src/main.c
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/pwn/hard/wpctftpd/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

include  include "include/conf.h" include  // for strcasecmp (may be unused after refactor) include "include/wp_ftp_session.h" define CONTROL_PORT 21

## Concept

include  include "include/conf.h" include  // for strcasecmp (may be unused after refactor) include "include/wp_ftp_session.h" define CONTROL_PORT 21

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- binary_exploitation

## Tools

strings

## Phases

### analysis: Review the documented script

include  include "include/conf.h" include  // for strcasecmp (may be unused after refactor) include "include/wp_ftp_session.h" define CONTROL_PORT 21

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include "include/conf.h"
#include  // for strcasecmp (may be unused after refactor)
#include "include/wp_ftp_session.h"

#define CONTROL_PORT 21

// Session handling moved to wp_ftp_session.c

static int create_listen_socket(uint16_t port) {
    int fd = socket(AF_INET, SOCK_STREAM, 0);
    if (fd ]\n", prog);
}

int main(int argc, char **argv) {
    int port = CONTROL_PORT; // default
    for (int i = 1; i = argc) {
                fprintf(stderr, "-p requires a port number\n");
                return 1;
            }
            char *end = NULL;
            long v = strtol(argv[++i], &end, 10);
            if (!end || *end || v  65535) {
                fprintf(stderr, "Invalid port: %s\n", argv[i]);
                return 1;
            }
            port = (int) v;
        } else if (strcmp(argv[i], "-h") == 0 || strcmp(argv[i], "--help") == 0) {
            print_usage(argv[0]);
            return 0;
        } else {
            fprintf(stderr, "Unknown argument: %s\n", argv[i]);
            print_usage(argv[0]);
            return 1;
        }
    }

    init_pool();

    signal(SIGCHLD, SIG_IGN); // avoid zombies

    int listen_fd = create_listen_socket((uint16_t) port);
    if (listen_fd < 0) {
        perror("bind/listen");
        if (port == 21) fprintf(stderr, "(Hint: need root or cap_net_bind_service for port 21)\n");
        return 1;
    }
    printf("wpctftpd listening on port %d\n", port);
    fflush(stdout);

    while (1) {
        struct sockaddr_in caddr;
        socklen_t clen = sizeof(caddr);
        int cfd = accept(listen_fd, (struct sockaddr *) &caddr, &clen);
        if (cfd < 0) {
            if (errno == EINTR) continue;
            else break;
        }
        pid_t pid = fork();
        if (pid < 0) {
            close(cfd);
            continue;
        }
        if (pid == 0) {
            // child
            close(listen_fd);
            process_session(cfd, &caddr);
            destroy_pool();
            _exit(0); // terminate child after single session
        } else {
            // parent
            close(cfd);
        }
    }

    close(listen_fd);
    destroy_pool();
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/pwn/hard/wpctftpd/src/main.c`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/pwn/hard/wpctftpd/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
