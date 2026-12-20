# logging

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BB95DFEA973D698F`
> Repository: PascalCTF/PascalCTF-2026
> Original path: pwn05/src/logging.c
> Source: https://github.com/PascalCTF/PascalCTF-2026/blob/20b80a2173b1d9459eba553c6576e4eee39f5179/pwn05/src/logging.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** PascalCTF 2026
**Difficulty:** 

## Description

define _POSIX_C_SOURCE 200809L include "entities.h" include  include  include  include  include  include "lives.h"

## Concept

define _POSIX_C_SOURCE 200809L include "entities.h" include  include  include  include  include  include "lives.h"

## Objective

Use the documented logging script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- logging
- miscellaneous

## Phases

### analysis: Review the documented script

define _POSIX_C_SOURCE 200809L include "entities.h" include  include  include  include  include  include "lives.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: logging

Run the documented logging script with challenge-specific values.

```c
#define _POSIX_C_SOURCE 200809L
#include "entities.h"
#include 
#include 
#include 
#include 
#include 
#include "lives.h"

static struct LogBuffer log_buffer;

// Initializes the logging system.
int init_logging() {
  if (pthread_mutex_init(&log_buffer.mutex, NULL) != 0) {
    return -1;
  }

  log_buffer.is_running = true;

  if (thrd_create(&log_buffer.thread, log_thread, &log_buffer) != thrd_success) {
    return -1;
  }

  return 0;
}

// Signals log_thread to reset the logging system.
void reset_logging() {
  pthread_mutex_lock(&log_buffer.mutex);
  log_buffer.reset = true;
  pthread_mutex_unlock(&log_buffer.mutex);
  
  // Wait for log_thread to process the reset
  while (log_buffer.reset) {
    thrd_sleep(&(struct timespec){.tv_nsec = 100000000}, NULL);  // 100ms
  }
}

// Guarantees thread-safe access to the log buffer. Returns NULL if the log
// buffer is full.
struct Log *get_log() {
  if (log_buffer.index >= LOG_BUFFER_SIZE) {
    return NULL;
  }

  struct Log *log = malloc(sizeof(struct Log));
  if (!log) {
    exit(1);
  }
  memset(log, 0, sizeof(struct Log));

  log_buffer.logs[log_buffer.index++] = log;

  return log;
}

// Creates a new log entry by adding message to queue. Returns -1 if queue is full.
int log_message(char *message) {
  pthread_mutex_lock(&log_buffer.mutex);
  if (log_buffer.queue_index >= LOG_QUEUE_SIZE) {
    pthread_mutex_unlock(&log_buffer.mutex);
    return -1;
  }
  strncpy(log_buffer.queue[log_buffer.queue_index++], message, PACKET_DATA_SIZE - 1);
  pthread_mutex_unlock(&log_buffer.mutex);
  return 0;
}

void show_logs() {
  pthread_mutex_lock(&log_buffer.mutex);

  for (int i = 0; i message);
  }

  pthread_mutex_unlock(&log_buffer.mutex);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `PascalCTF/PascalCTF-2026`
- Path: `pwn05/src/logging.c`
- Commit: `20b80a2173b1d9459eba553c6576e4eee39f5179`
- URL: https://github.com/PascalCTF/PascalCTF-2026/blob/20b80a2173b1d9459eba553c6576e4eee39f5179/pwn05/src/logging.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
