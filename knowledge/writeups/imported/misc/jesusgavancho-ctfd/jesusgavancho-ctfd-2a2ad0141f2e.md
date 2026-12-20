# server

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7C30298C1607479`
> Repository: jesusgavancho/CTFd
> Original path: services/HighLow/src/server.c
> Source: https://github.com/jesusgavancho/CTFd/blob/8d97031388dc7cef1e8ec1c7aeca7f85443973d8/services/HighLow/src/server.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTFd
**Difficulty:** 

## Description

include "server.h" include  include  include  include  include

## Concept

include "server.h" include  include  include  include  include

## Objective

Use the documented server script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- server
- miscellaneous

## Phases

### analysis: Review the documented script

include "server.h" include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: server

Run the documented server script with challenge-specific values.

```c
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

## Source

- Repository: `jesusgavancho/CTFd`
- Path: `services/HighLow/src/server.c`
- Commit: `8d97031388dc7cef1e8ec1c7aeca7f85443973d8`
- URL: https://github.com/jesusgavancho/CTFd/blob/8d97031388dc7cef1e8ec1c7aeca7f85443973d8/services/HighLow/src/server.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
