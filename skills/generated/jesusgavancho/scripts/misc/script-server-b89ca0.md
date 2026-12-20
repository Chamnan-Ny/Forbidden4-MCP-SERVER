---
id: script-server-b89ca0
name: server
description: include "server.h" include include include include include
category: misc
triggers: [server, miscellaneous]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctfd-2a2ad0141f2e
source_type: script
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# server

> Converted from a script record. **Reference only:** this is
> challenge-specific exploit or analysis code. Keep `auto: false`
> and `trusted: false` unless it is reviewed and tested against a
> fixture.

**Source:** `jesusgavancho-ctfd-2a2ad0141f2e.json` (`TECH-C7C30298C1607479`)
**Source validation:** `imported`

## When to use

- server
- miscellaneous

## Steps

### 1. Review the documented script

include "server.h" include include include include include

**Expected:** The script's inputs and assumptions match the target.

### 2. server

Run the documented server script with challenge-specific values.

```bash
#include "server.h"
#include 
#include 
#include 
#include 
#include 

int handle_server(int epfd, struct epoll_event * evt, Client ** available) {
    int s, flags;
    Client * client;
    struct epoll_event cevt;
    while ((s = accept(evt->data.fd, NULL, NULL)) > 0) {
        flags = fcntl(s, F_GETFL);
        if (fcntl(s, F_SETFL, flags | O_NONBLOCK) == 0 && (client = client_pop(available))) {
            client_init(client, s);
            cevt.events = EPOLLIN;
            cevt.data.ptr = client;
            epoll_ctl(epfd, EPOLL_CTL_ADD, s, &cevt);
        } else {
            close(s);
        }
    }
    return 1;
}

int create_server(unsigned short port) {
    int server;
    int flags;
    struct sockaddr_in addr;

    server = socket(AF_INET, SOCK_STREAM, 0);
    if (server < 0) {
        return -1;
    }

    flags = 1;
    if (setsockopt(server, SOL_SOCKET, SO_REUSEADDR, &flags, sizeof(flags)) < 0) {
        close(server);
        return -1;
    }

    flags = fcntl(server, F_GETFL);
    if (fcntl(server, F_SETFL, flags | O_NONBLOCK) < 0) {
        close(server);
        return -1;
    }

    addr.sin_family = AF_INET;
    addr.sin_port = htons(port);
    addr.sin_addr.s_addr = htonl(INADDR_ANY);

    if (bind(server, (struct sockaddr*)&addr, sizeof(addr)) < 0) {
        close(server);
        return -1;
    }

    if (listen(server, 10) < 0) {
        close(server);
        return -1;
    }

    return server;
}
```

**Expected:** The script produces the documented output or exploit result.

## Placeholders to review

`NULL`, `F_GETFL`, `F_SETFL`, `O_NONBLOCK`, `EPOLLIN`, `EPOLL_CTL_ADD`, `AF_INET`, `SOCK_STREAM`, `SOL_SOCKET`, `SO_REUSEADDR`, `INADDR_ANY`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
