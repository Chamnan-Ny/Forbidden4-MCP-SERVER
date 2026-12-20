# httpd

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5FAB4AC01AD1AA0D`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/web/now-you-c-me/dist/app/httpd.c
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/now-you-c-me/dist/app/httpd.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

include "httpd.h" include  include  include  include  include  include  include  include  include  include  define MAX_CONNECTIONS 10000 define BUF_SIZE 65535 define QUEUE_SIZE 1000000

## Concept

include "httpd.h" include  include  include  include  include  include  include  include  include  include  define MAX_CONNECTIONS 10000 define BUF_SIZE 65535 define QUEUE_SIZE 1000000

## Objective

Use the documented httpd script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- httpd
- web_exploitation

## Phases

### analysis: Review the documented script

include "httpd.h" include  include  include  include  include  include  include  include  include  include  define MAX_CONNECTIONS 10000 define BUF_SIZE 65535 define QUEUE_SIZE 1000000

**Expected:** The script's inputs and assumptions match the target.

### exploitation: httpd

Run the documented httpd script with challenge-specific values.

```c
#include "httpd.h"

#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define MAX_CONNECTIONS 10000
#define BUF_SIZE 65535
#define QUEUE_SIZE 1000000

static int listenfd;
int *clients;
static void start_server(const char *);
static void respond(int);

static char *buf;
static char *curr_buf;

// Client request
char *method, // "GET" or "POST"
    *uri,     // "/index.html" things before '?'
    *qs,      // "a=1&b=2" things after  '?'
    *prot,    // "HTTP/1.1"
    *payload; // for POST

short payload_size;

void serve_forever(const char *PORT) {
  struct sockaddr_in clientaddr;
  socklen_t addrlen;

  int slot = 0;

  // create shared memory for client slot array
  clients = mmap(NULL, sizeof(*clients) * MAX_CONNECTIONS,
                 PROT_READ | PROT_WRITE, MAP_ANONYMOUS | MAP_SHARED, -1, 0);

  // Setting all elements to -1: signifies there is no client connected
  int i;
  for (i = 0; i ai_next) {
    int option = 1;
    listenfd = socket(p->ai_family, p->ai_socktype, 0);
    setsockopt(listenfd, SOL_SOCKET, SO_REUSEADDR, &option, sizeof(option));
    if (listenfd == -1)
      continue;
    if (bind(listenfd, p->ai_addr, p->ai_addrlen) == 0)
      break;
  }
  if (p == NULL) {
    perror("socket() or bind()");
    exit(1);
  }

  freeaddrinfo(res);

  // listen for incoming connections
  if (listen(listenfd, QUEUE_SIZE) != 0) {
    perror("listen() error");
    exit(1);
  }
}

// get request header by name
char *request_header(const char *name) {
  header_t *h = reqhdr;
  while (h->name) {
    if (strcmp(h->name, name) == 0)
      return h->value;
    h++;
  }
  return NULL;
}

// get all request headers
header_t *request_headers(void) { return reqhdr; }

// Handle escape characters (%xx)
static void uri_unescape(char *uri) {
  char chr = 0;
  char *src = uri;
  char *dst = uri;

  // Skip inital non encoded character
  while (*src && !isspace((int)(*src)) && (*src != '%'))
    src++;

  // Replace encoded characters with corresponding code.
  dst = src;
  while (*src && !isspace((int)(*src))) {
    if (*src == '+')
      chr = ' ';
    else if ((*src == '%') && src[1] && src[2]) {
      src++;
      chr = ((*src & 0x0F) + 9 * (*src > '9')) * 16;
      src++;
      chr += ((*src & 0x0F) + 9 * (*src > '9'));
    } else
      chr = *src;
    *dst++ = chr;
    src++;
  }
  *dst = '\0';
}

// client connection
void respond(int slot) {
  int rcvd;

  buf = malloc(BUF_SIZE);
  rcvd = recv(clients[slot], buf, BUF_SIZE - 1, 0);

  if (rcvd name = key;
        h->value = val;
        h++;
        fprintf(stderr, "[H] %s: %s\n", key, val);
        t = val + 1 + strlen(val);
        if (t[1] == '\r' && t[2] == '\n')
          break;
      }
      t = strtok(NULL, "\r\n");
      t2 = request_header("Content-Length"); // and the related header if there is
      payload = t;
      payload_size = t2 ? atoi(t2) : 0;

      int remaining = rcvd - (t - curr_buf) - payload_size;
      
      // call router
      route();

      if (remaining <= 0) {
        break;
      } else {
        curr_buf = t + payload_size;
        rcvd = remaining;
        for (int i = 0; i < 30; i++) {
          reqhdr[i].name = NULL;
          reqhdr[i].value = NULL;
        }
      }
    }
    
    // tidy up
    fflush(stdout);
    shutdown(STDOUT_FILENO, SHUT_WR);
    close(STDOUT_FILENO);
  }

  free(buf);
  clients[slot] = -1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/web/now-you-c-me/dist/app/httpd.c`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/now-you-c-me/dist/app/httpd.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
