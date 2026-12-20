# shifty mem

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F14A2935AD0E5695`
> Repository: downunderctf/Challenges_2023_Public
> Original path: pwn/shifty-mem/publish/shifty_mem.c
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/pwn/shifty-mem/publish/shifty_mem.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

include  include  include  include  include  include  include  define MAX_STR_LEN 128

## Concept

include  include  include  include  include  include  include  define MAX_STR_LEN 128

## Objective

Use the documented shifty mem script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- shifty mem
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  define MAX_STR_LEN 128

**Expected:** The script's inputs and assumptions match the target.

### exploitation: shifty mem

Run the documented shifty mem script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define MAX_STR_LEN 128

typedef struct req {
    unsigned char len;
    char shift;
    char buf[MAX_STR_LEN];
} shm_req_t;

void shift_str(char* str, int len, char shift, char out[MAX_STR_LEN]) {
    for(int i = 0; i \n", argv[0]);
        exit(1);
    }

    char* name = argv[1];
    mode_t old_umask = umask(0);
    int fd = shm_open(name, O_CREAT | O_RDWR | O_TRUNC | O_EXCL, S_IRWXU | S_IRWXG | S_IRWXO);
    umask(old_umask);
    if(fd == -1) {
        fprintf(stderr, "shm_open error");
        exit(1);
    }

    if(ftruncate(fd, sizeof(shm_req_t)) == -1) {
        fprintf(stderr, "ftruncate error");
        exit(1);
    }

    shm_req_t* shm_req = mmap(NULL, sizeof(shm_req_t), PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if(shm_req == MAP_FAILED) {
        fprintf(stderr, "mmap error");
        exit(1);
    }

    shm_req->len = -1;
    shm_req->shift = 0;

    usleep(10000);
    close(fd);
    shm_unlink(name);

    while(1) {
        if(shm_req->len len > MAX_STR_LEN) {
            continue;
        }

        if(shm_req->len == 0) {
            return 0;
        }

        shift_str(shm_req->buf, shm_req->len, shm_req->shift, out);
        printf("%s\n", out);
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `pwn/shifty-mem/publish/shifty_mem.c`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/pwn/shifty-mem/publish/shifty_mem.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
