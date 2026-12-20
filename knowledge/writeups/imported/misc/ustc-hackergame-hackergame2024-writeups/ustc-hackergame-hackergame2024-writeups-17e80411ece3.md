# Alice

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B82D10EA704BA662`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Jemmy/看不见的彼方/solve1/Alice.c
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/看不见的彼方/solve1/Alice.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  include  include  include  include  define MY_FILE "/space/file" define MY_FILE1 "/space/file1" define MY_FILE2 "/space/file2" define MY_TMP_FILE "/space/tmp_file" define BUF_SIZE (1024 * 1024) define STATE_SIZE 128 define A_BUF_KEY 0x1234 define B_BUF_KEY 0x5678 define A_STATE_KEY 0x9abc define B_STATE_KEY 0xdef0

## Concept

include  include  include  include  include  include  include  include  include  include  include  include  define MY_FILE "/space/file" define MY_FILE1 "/space/file1" define MY_FILE2 "/space/file2" define MY_TMP_FILE "/space/tmp_file" define BUF_SIZE (1024 * 1024) define STATE_SIZE 128 define A_BUF_KEY 0x1234 define B_BUF_KEY 0x5678 define A_STATE_KEY 0x9abc define B_STATE_KEY 0xdef0

## Objective

Use the documented Alice script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- Alice
- miscellaneous
- Bob

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include  include  include  define BUF_SIZE (1024 * 1024) define STATE_SIZE 128 define A_BUF_KEY 0x1234 define B_BUF_KEY 0x5678 define A_STATE_KEY 0x9abc define B_STATE_KEY 0xdef0

**Expected:** The script's inputs and assumptions match the target.

### exploitation: Alice

Run the documented Alice script with challenge-specific values.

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

#define BUF_SIZE (1024 * 1024)
#define STATE_SIZE 128
#define A_BUF_KEY 0x1234
#define B_BUF_KEY 0x5678
#define A_STATE_KEY 0x9abc
#define B_STATE_KEY 0xdef0

int main(int argc, char *argv[])
{
    int shmid_A_buf = -1, shmid_B_buf = -1, shmid_A_state = -1, shmid_B_state = -1;
    char *shmp_A_buf = NULL, *shmp_B_buf = NULL;
    volatile char *shmp_A_state = NULL, *shmp_B_state = NULL;

    if ((shmid_A_buf = shmget(A_BUF_KEY, BUF_SIZE, 0666 | IPC_CREAT)) == -1 || (shmid_B_buf = shmget(B_BUF_KEY, BUF_SIZE, 0666 | IPC_CREAT)) == -1 || (shmid_A_state = shmget(A_STATE_KEY, STATE_SIZE, 0666 | IPC_CREAT)) == -1 || (shmid_B_state = shmget(B_STATE_KEY, STATE_SIZE, 0666 | IPC_CREAT)) == -1)
    {
        perror("Shmget");
        return 1;
    }

    if ((shmp_A_buf = shmat(shmid_A_buf, NULL, 0)) == (void *)-1 || (shmp_B_buf = shmat(shmid_B_buf, NULL, 0)) == (void *)-1 || (shmp_A_state = shmat(shmid_A_state, NULL, 0)) == (void *)-1 || (shmp_B_state = shmat(shmid_B_state, NULL, 0)) == (void *)-1)
    {
        perror("Shmat");
        return 1;
    }

    int fd;
    if ((fd = open("fileA", O_RDWR)) == -1)
    {
        perror("Open");
        return 1;
    }

    void *buf = (char *)mmap(NULL, 128 * BUF_SIZE, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (buf == MAP_FAILED)
    {
        perror("Mmap");
        return 1;
    }

    for (int round = 0; round < 128; ++round)
    {
        printf("Round %d\n", round);
        memcpy(shmp_A_buf, buf + round * BUF_SIZE, BUF_SIZE);
        shmp_A_state[round] = 1;
        printf("Copied to shared memory, waiting for Bob to share his data\n");
        while (shmp_B_state[round] != 1)
            usleep(100);
        printf("Bob has shared his data, copying to file\n");
        memcpy(buf + round * BUF_SIZE, shmp_B_buf, BUF_SIZE);
        shmp_B_state[round] = 2;
        printf("Copied to file, waiting for Bob to copy his data\n");
        while (shmp_A_state[round] != 2)
            usleep(100);
    }

    munmap(buf, 128 * BUF_SIZE);
    close(fd);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: Bob

Run the documented Bob script with challenge-specific values.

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

#define BUF_SIZE (1024 * 1024)
#define STATE_SIZE 128
#define A_BUF_KEY 0x1234
#define B_BUF_KEY 0x5678
#define A_STATE_KEY 0x9abc
#define B_STATE_KEY 0xdef0

int main(int argc, char *argv[])
{
    int shmid_A_buf = -1, shmid_B_buf = -1, shmid_A_state = -1, shmid_B_state = -1;
    char *shmp_A_buf = NULL, *shmp_B_buf = NULL;
    volatile char *shmp_A_state = NULL, *shmp_B_state = NULL;

    if ((shmid_A_buf = shmget(A_BUF_KEY, BUF_SIZE, 0666 | IPC_CREAT)) == -1 || (shmid_B_buf = shmget(B_BUF_KEY, BUF_SIZE, 0666 | IPC_CREAT)) == -1 || (shmid_A_state = shmget(A_STATE_KEY, STATE_SIZE, 0666 | IPC_CREAT)) == -1 || (shmid_B_state = shmget(B_STATE_KEY, STATE_SIZE, 0666 | IPC_CREAT)) == -1)
    {
        perror("Shmget");
        return 1;
    }

    if ((shmp_A_buf = shmat(shmid_A_buf, NULL, 0)) == (void *)-1 || (shmp_B_buf = shmat(shmid_B_buf, NULL, 0)) == (void *)-1 || (shmp_A_state = shmat(shmid_A_state, NULL, 0)) == (void *)-1 || (shmp_B_state = shmat(shmid_B_state, NULL, 0)) == (void *)-1)
    {
        perror("Shmat");
        return 1;
    }

    int fd;
    if ((fd = open("fileB", O_RDWR)) == -1)
    {
        perror("Open");
        return 1;
    }

    void *buf = (char *)mmap(NULL, 128 * BUF_SIZE, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (buf == MAP_FAILED)
    {
        perror("Mmap");
        return 1;
    }

    for (int round = 0; round < 128; ++round)
    {
        printf("Round %d\n", round);
        memcpy(shmp_B_buf, buf + round * BUF_SIZE, BUF_SIZE);
        shmp_B_state[round] = 1;
        printf("Copied to shared memory, waiting for Alice to share his data\n");
        while (shmp_A_state[round] != 1)
            usleep(100);
        printf("Alice has shared his data, copying to file\n");
        memcpy(buf + round * BUF_SIZE, shmp_A_buf, BUF_SIZE);
        shmp_A_state[round] = 2;
        printf("Copied to file, waiting for Alice to copy his data\n");
        while (shmp_B_state[round] != 2)
            usleep(100);
    }

    munmap(buf, 128 * BUF_SIZE);
    close(fd);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include  include  include  include  define MY_FILE "/space/file" define MY_FILE1 "/space/file1" define MY_FILE2 "/space/file2" define MY_TMP_FILE "/space/tmp_file" define BUF_SIZE (1024 * 1024) define STATE_SIZE 128 define A_BUF_KEY 0x1234 define B_BUF_KEY 0x5678 define A_STATE_KEY 0x9abc define B_STATE_KEY 0xdef0

**Expected:** The script's inputs and assumptions match the target.

### exploitation: Alice

Run the documented Alice script with challenge-specific values.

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

// #define MY_FILE "./A/file"
// #define MY_FILE1 "./A/file1"
// #define MY_FILE2 "./A/file2"
// #define MY_TMP_FILE "./A/file_tmp"

#define MY_FILE "/space/file"
#define MY_FILE1 "/space/file1"
#define MY_FILE2 "/space/file2"
#define MY_TMP_FILE "/space/tmp_file"

#define BUF_SIZE (1024 * 1024)
#define STATE_SIZE 128
#define A_BUF_KEY 0x1234
#define B_BUF_KEY 0x5678
#define A_STATE_KEY 0x9abc
#define B_STATE_KEY 0xdef0

int main(int argc, char *argv[])
{
    int shmid_A_buf = -1, shmid_B_buf = -1, shmid_A_state = -1, shmid_B_state = -1;
    char *shmp_A_buf = NULL, *shmp_B_buf = NULL;
    volatile char *shmp_A_state = NULL, *shmp_B_state = NULL;

    if ((shmid_A_buf = shmget(A_BUF_KEY, BUF_SIZE, 0666 | IPC_CREAT)) == -1 || (shmid_B_buf = shmget(B_BUF_KEY, BUF_SIZE, 0666 | IPC_CREAT)) == -1 || (shmid_A_state = shmget(A_STATE_KEY, STATE_SIZE, 0666 | IPC_CREAT)) == -1 || (shmid_B_state = shmget(B_STATE_KEY, STATE_SIZE, 0666 | IPC_CREAT)) == -1)
    {
        perror("Shmget");
        return 1;
    }

    if ((shmp_A_buf = shmat(shmid_A_buf, NULL, 0)) == (void *)-1 || (shmp_B_buf = shmat(shmid_B_buf, NULL, 0)) == (void *)-1 || (shmp_A_state = shmat(shmid_A_state, NULL, 0)) == (void *)-1 || (shmp_B_state = shmat(shmid_B_state, NULL, 0)) == (void *)-1)
    {
        perror("Shmat");
        return 1;
    }

    int fd0 = -1, fd1 = -1;
    if ((fd0 = open(MY_FILE, O_RDWR)) == -1 || (fd1 = open(MY_FILE2, O_RDWR | O_CREAT, 0666)) == -1)
    {
        perror("Open");
        return 1;
    }

    for (int round = 0; round  tmp %d\n", round);
        memcpy(shmp_A_buf, buf0, BUF_SIZE);
        memcpy(buf0, buf1, BUF_SIZE);
        memcpy(buf1, shmp_A_buf, BUF_SIZE);

        if (munmap(buf0, BUF_SIZE) != 0 || munmap(buf1, BUF_SIZE) != 0)
        {
            perror("Munmap");
            return 1;
        }
        if (ftruncate(fd0, (63 - round) * BUF_SIZE) != 0)
        {
            perror("Ftruncate fd0");
            return 1;
        }
    }
    if (close(fd0) != 0 || close(fd1) != 0)
    {
        perror("Close");
        return 1;
    }

    if ((fd0 = open(MY_TMP_FILE, O_RDWR)) == -1 || (fd1 = open(MY_FILE1, O_RDWR | O_CREAT, 0666)) == -1)
    {
        perror("Open");
        return 1;
    }

    for (int round = 0; round  file1 %d\n", round);
        memcpy(shmp_A_buf, buf0, BUF_SIZE);
        memcpy(buf0, buf1, BUF_SIZE);
        memcpy(buf1, shmp_A_buf, BUF_SIZE);

        if (munmap(buf0, BUF_SIZE) != 0 || munmap(buf1, BUF_SIZE) != 0)
        {
            perror("Munmap");
            return 1;
        }
        if (ftruncate(fd0, (63 - round) * BUF_SIZE) != 0)
        {
            perror("Ftruncate fd0");
            return 1;
        }
    }
    if (close(fd0) != 0 || close(fd1) != 0)
    {
        perror("Close");
        return 1;
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: Bob

Run the documented Bob script with challenge-specific values.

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

// #define MY_FILE "./B/file"
// #define MY_FILE1 "./B/file1"
// #define MY_FILE2 "./B/file2"
// #define MY_TMP_FILE "./B/file_tmp"

#define MY_FILE "/space/file"
#define MY_FILE1 "/space/file1"
#define MY_FILE2 "/space/file2"
#define MY_TMP_FILE "/space/tmp_file"

#define BUF_SIZE (1024 * 1024)
#define STATE_SIZE 128
#define A_BUF_KEY 0x1234
#define B_BUF_KEY 0x5678
#define A_STATE_KEY 0x9abc
#define B_STATE_KEY 0xdef0

int main(int argc, char *argv[])
{
    int shmid_A_buf = -1, shmid_B_buf = -1, shmid_A_state = -1, shmid_B_state = -1;
    char *shmp_A_buf = NULL, *shmp_B_buf = NULL;
    volatile char *shmp_A_state = NULL, *shmp_B_state = NULL;

    if ((shmid_A_buf = shmget(A_BUF_KEY, BUF_SIZE, 0666 | IPC_CREAT)) == -1 || (shmid_B_buf = shmget(B_BUF_KEY, BUF_SIZE, 0666 | IPC_CREAT)) == -1 || (shmid_A_state = shmget(A_STATE_KEY, STATE_SIZE, 0666 | IPC_CREAT)) == -1 || (shmid_B_state = shmget(B_STATE_KEY, STATE_SIZE, 0666 | IPC_CREAT)) == -1)
    {
        perror("Shmget");
        return 1;
    }

    if ((shmp_A_buf = shmat(shmid_A_buf, NULL, 0)) == (void *)-1 || (shmp_B_buf = shmat(shmid_B_buf, NULL, 0)) == (void *)-1 || (shmp_A_state = shmat(shmid_A_state, NULL, 0)) == (void *)-1 || (shmp_B_state = shmat(shmid_B_state, NULL, 0)) == (void *)-1)
    {
        perror("Shmat");
        return 1;
    }

    int fd0 = -1, fd1 = -1;
    if ((fd0 = open(MY_FILE2, O_RDWR)) == -1 || (fd1 = open(MY_FILE1, O_RDWR)) == -1)
    {
        perror("Open");
        return 1;
    }

    for (int round = 0; round  tmp %d\n", round);
        memcpy(shmp_B_buf, buf0, BUF_SIZE);
        memcpy(buf0, buf1, BUF_SIZE);
        memcpy(buf1, shmp_B_buf, BUF_SIZE);

        if (munmap(buf0, BUF_SIZE) != 0 || munmap(buf1, BUF_SIZE) != 0)
        {
            perror("Munmap");
            return 1;
        }
        if (ftruncate(fd0, (127 - round) * BUF_SIZE) != 0)
        {
            perror("Ftruncate fd0");
            return 1;
        }
    }
    if (close(fd0) != 0 || close(fd1) != 0)
    {
        perror("Close");
        return 1;
    }

    if ((fd0 = open(MY_TMP_FILE, O_RDWR)) == -1 || (fd1 = open(MY_FILE, O_RDWR | O_CREAT, 0666)) == -1)
    {
        perror("Open");
        return 1;
    }

    for (int round = 0; round  file1 %d\n", round);
        memcpy(shmp_B_buf, buf0, BUF_SIZE);
        memcpy(buf0, buf1, BUF_SIZE);
        memcpy(buf1, shmp_B_buf, BUF_SIZE);

        if (munmap(buf0, BUF_SIZE) != 0 || munmap(buf1, BUF_SIZE) != 0)
        {
            perror("Munmap");
            return 1;
        }
        if (ftruncate(fd0, (127 - round) * BUF_SIZE) != 0)
        {
            perror("Ftruncate fd0");
            return 1;
        }
    }
    if (close(fd0) != 0 || close(fd1) != 0)
    {
        perror("Close");
        return 1;
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Jemmy/看不见的彼方/solve1/Alice.c`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/看不见的彼方/solve1/Alice.c
- Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/看不见的彼方/solve1/Bob.c
- Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/看不见的彼方/solve2/Alice.c
- Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/看不见的彼方/solve2/Bob.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
