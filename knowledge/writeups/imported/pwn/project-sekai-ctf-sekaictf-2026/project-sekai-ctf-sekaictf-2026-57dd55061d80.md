# chal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0805D8F76DEB89A6`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: pwn/echo-chamber/challenge/chal.c
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/pwn/echo-chamber/challenge/chal.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include  include  include  include  include  include  include  include  include  include  include  define LISTEN_BACKLOG 128

## Concept

define _GNU_SOURCE include  include  include  include  include  include  include  include  include  include  include  include  include  include  define LISTEN_BACKLOG 128

## Objective

Use the documented chal script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chal
- binary_exploitation

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include  include  include  include  include  include  include  include  include  include  include  define LISTEN_BACKLOG 128

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chal

Run the documented chal script with challenge-specific values.

```c
#define _GNU_SOURCE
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
#include 
#include 
#include 
#include 

#define LISTEN_BACKLOG 128

static int create_server_socket(int port) {
  int fd = socket(AF_INET, SOCK_STREAM, 0);
  if (fd  64)
    return;

  if (bits  0 && (value & (1ULL key, key) == 0)
      return headers;
    headers = headers->next;
  }
  return NULL;
}

void handle_post(int fd, const char *path, const Header *headers, char *body,
                 size_t body_len) {
  response_code(fd, 200, "OK");
  response_header(fd, "PATH", path);
  response_content_length(fd, body_len);
  respond(fd, "\r\n");
  writen(fd, body, body_len);
}

void handle_get(int fd, const char *path, const Header *headers) {
  response_code(fd, 200, "OK");
  response_content_length(fd, strlen(RESPONSE_GET_BODY));
  respond(fd, "\r\n");
  respond(fd, RESPONSE_GET_BODY);
}

void *handle_connection(void *arg) {
  Worker *self = (Worker *)arg;
  char buf[0x1000];
  char path[0x1000];
  char *method;
  Header *headers;
  char *body;
  bool keep_alive;

  guard_region();
  sem_post(&self->started);

  while (1) {
    sem_wait(&self->job);

  keep_going:
    method = NULL;
    headers = NULL;
    body = NULL;
    keep_alive = false;

    read_until(self->fd, buf, "\r\n", sizeof(buf));
    for (int i = 0; i = sizeof(path))
      goto malformed;
    memcpy(path, buf_path, path_len);
    path[path_len] = 0;

    char *ver = &buf_path[path_len + 1];
    if (strcmp(ver, HTTP_VERSION "\r\n") != 0)
      goto malformed;

    while (true) {
      read_until(self->fd, buf, "\r\n", sizeof(buf));
      if (strcmp(buf, "\r\n") == 0)
        break;
      char *end = strstr(buf, "\r\n");
      char *delim = strstr(buf, ": ");
      if (!end || !delim)
        goto malformed;
      char *key = buf;
      char *val = delim + 2;
      *delim = 0;
      *end = 0;

      int key_len = strlen(key);

      Header *header = malloc(sizeof(Header) + key_len + 1 + strlen(val) + 1);
      strcpy(&header->key[0], key);
      strcpy(&header->key[key_len + 1], val);
      header->val = &header->key[key_len + 1];
      header->next = headers;
      headers = header;
    }

    Header *connection = find_header(headers, "Connection");
    keep_alive = connection && strcmp(connection->val, "keep-alive") == 0;

    Header *content_length = find_header(headers, "Content-Length");

    if (strcmp(method, "POST") == 0) {
      if (!content_length)
        goto malformed;

      char *end = NULL;
      size_t body_len = strtoll(content_length->val, &end, 10);
      if (end && *end != 0)
        goto malformed;

      body = malloc(body_len + 1);
      size_t nbytes = readn(self->fd, body, body_len);
      if (nbytes != body_len)
        goto malformed;
      body[nbytes] = 0;
      handle_post(self->fd, path, headers, body, body_len);
    } else {
      handle_get(self->fd, path, headers);
    }
    goto done;

  malformed:
    respond(self->fd, RESPONSE_MALFORMED);

  done:
    free(body);
    while (headers) {
      Header *next = headers->next;
      free(headers);
      headers = next;
    }

    if (keep_alive) {
      goto keep_going;
    } else {
      close(self->fd);
      pthread_mutex_lock(&self->lock);
      self->fd = -1;
      pthread_mutex_unlock(&self->lock);
    }
  }
  return NULL;
}

int main() {
  int port = 9999;
  int listen_fd = -1;
  Worker *workers = NULL;

  setbuf(stdout, NULL);
  setbuf(stdin, NULL);
  signal(SIGPIPE, SIG_IGN);
  guard_region();

  listen_fd = create_server_socket(port);
  if (listen_fd lock) == 0) {
        if (free->fd lock);
      }
      free = free->next;
    }

    if (free) {
      free->fd = fd;
      pthread_mutex_unlock(&free->lock);
      sem_post(&free->job);
    } else {
      free = malloc(sizeof(Worker));
      free->next = workers;
      workers = free;
      pthread_mutex_init(&free->lock, NULL);
      sem_init(&free->job, 0, 1);
      sem_init(&free->started, 0, 0);
      free->fd = fd;
      pthread_t tid;
      pthread_create(&tid, NULL, handle_connection, free);
      sem_wait(&free->started);
    }
  }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `pwn/echo-chamber/challenge/chal.c`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/pwn/echo-chamber/challenge/chal.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
