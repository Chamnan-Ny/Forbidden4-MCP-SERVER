# server

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D818C99478CAC76`
> Repository: BSidesSF/ctf-2023-release
> Original path: getout1-warmup/challenge/server/server.c
> Source: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/getout1-warmup/challenge/server/server.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2023 Release
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  include  include "server.h" define TIMEOUT 60

## Concept

include  include  include  include  include  include  include  include  include  include "server.h" define TIMEOUT 60

## Objective

Use the documented server script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- server
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include  include "server.h" define TIMEOUT 60

**Expected:** The script's inputs and assumptions match the target.

### exploitation: server

Run the documented server script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#include "server.h"

// #define DEBUG
#define TIMEOUT 60

int g_socket;
static void cleanup(int signal) {
  if(signal) {
    fprintf(stderr, "Caught signal %d\n", signal);
  } else {
    fprintf(stderr, "Cleaning up\n");
  }
  close(g_socket);
  exit(0);
}

void delete_zombies(void)
{
    int status;

    while (waitpid(-1, &status, WNOHANG) > 0) {
    }
}

void start_server(int port, handler_t *handler) {
	struct sockaddr_in servaddr, cli;

  signal(SIGTERM, cleanup);
  signal(SIGINT, cleanup);

	int server = socket(AF_INET, SOCK_STREAM, 0);
	if (server < 0) {
		perror("Couldn't create socket");
		exit(1);
	}

	bzero(&servaddr, sizeof(servaddr));
	servaddr.sin_family = AF_INET;
	servaddr.sin_addr.s_addr = htonl(INADDR_ANY);
	servaddr.sin_port = htons(port);

	if((bind(server, (struct sockaddr*)&servaddr, sizeof(servaddr))) != 0) {
		perror("Bind failed");
		exit(1);
	}

	if((listen(server, 128)) != 0) {
		printf("Listen failed\n");
		exit(1);
	}

  fprintf(stderr, "Listening on port %d..\n", port);
  for(;;) {
    unsigned int len = sizeof(cli);
    int s = accept(server, (struct sockaddr*)&cli, &len);
    if (s < 0) {
      perror("Accept failed");
      exit(1);
    }

    fprintf(stderr, "Accepted connection %d\n", s);

#ifdef DEBUG
    alarm(TIMEOUT);
    close(server);

    fprintf(stderr, "Not forking\n");
    g_socket = s;
    signal(SIGALRM, cleanup);
    handler(g_socket);
    cleanup(0);
    exit(0);
#else
    fprintf(stderr, "Cleaning up zombies...\n");
    signal(SIGCHLD, delete_zombies);

    fprintf(stderr, "Forking\n");
    int child = fork();
    if(!child) {
      // Child
      alarm(TIMEOUT);

      g_socket = s;
      signal(SIGALRM, cleanup);
      handler(g_socket);
      cleanup(0);
      exit(0);
    } else {
      // Server
      close(s);
    }
#endif
  }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `BSidesSF/ctf-2023-release`
- Path: `getout1-warmup/challenge/server/server.c`
- Commit: `d70810417443c014be4496ece97787db2d75e7ee`
- URL: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/getout1-warmup/challenge/server/server.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
