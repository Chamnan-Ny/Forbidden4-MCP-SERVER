# archive worker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B60C11BB65ACAD7`
> Repository: acisoru/GoCTF2026-TaskBased
> Original path: forensic/hard/src/challenge/user/archive_worker.c
> Source: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/forensic/hard/src/challenge/user/archive_worker.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** GoCTF 2026 TaskBased
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  include  include  include  include  include  include "flag_blob.h"

## Concept

include  include  include  include  include  include  include  include  include  include  include  include  include  include "flag_blob.h"

## Objective

Use the documented archive worker script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- archive worker
- forensics

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include  include  include  include  include  include "flag_blob.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: archive worker

Run the documented archive worker script with challenge-specific values.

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
#include 
#include 
#include 
#include 

#include "flag_blob.h"

static volatile sig_atomic_t keep_running = 1;

static void handle_signal(int signo)
{
    (void)signo;
    keep_running = 0;
}

static void install_signal_handlers(void)
{
    struct sigaction sa;

    memset(&sa, 0, sizeof(sa));
    sa.sa_handler = handle_signal;
    sigaction(SIGINT, &sa, NULL);
    sigaction(SIGTERM, &sa, NULL);
}

static void sleep_for(unsigned int seconds)
{
    struct timespec req = {
        .tv_sec = seconds,
        .tv_nsec = 0,
    };

    while (nanosleep(&req, &req) == -1 && errno == EINTR) {
    }
}

int main(void)
{
    char *heap_key;

    install_signal_handlers();
    prctl(PR_SET_NAME, "archive-worker", 0, 0, 0);

    heap_key = strdup(GHOSTWATCH_KEY);
    if (!heap_key) {
        perror("strdup");
        return 1;
    }

    while (keep_running) {
        int fd = open(GHOSTWATCH_TRIGGER_PATH, O_RDONLY);

        if (fd >= 0) {
            char sink[32];
            (void)read(fd, sink, sizeof(sink));
            close(fd);
        }

        sleep_for(20);
    }

    explicit_bzero(heap_key, strlen(heap_key));
    free(heap_key);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/GoCTF2026-TaskBased`
- Path: `forensic/hard/src/challenge/user/archive_worker.c`
- Commit: `c9086f7e926761c9576436b6ec667acb38d60515`
- URL: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/forensic/hard/src/challenge/user/archive_worker.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
