# alice

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA983873B4CD1556`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/GWDx/26/alice.c
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/GWDx/26/alice.c
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  include  include  include  include  include  define BUFSZ 512

## Concept

include  include  include  include  include  include  include  define BUFSZ 512

## Objective

Use the documented alice script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- alice
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  define BUFSZ 512

**Expected:** The script's inputs and assumptions match the target.

### exploitation: alice

Run the documented alice script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define BUFSZ 512

int main(int argc, char* argv[]) {
    int shmid;
    int ret;
    key_t key = 0x1234;
    char* shmadd;

    char secret[100];
    // open file /secret and read
    FILE* fp = fopen("/secret", "r");
    if (fp == NULL) {
        printf("open file failed");
        exit(1);
    }
    fgets(secret, 100, fp);

    //创建key值
    if (key == -1) {
        perror("ftok");
    }

    //创建共享内存
    shmid = shmget(key, BUFSZ, IPC_CREAT | 0666);
    if (shmid < 0) {
        perror("shmget");
        exit(-1);
    }

    //映射
    shmadd = shmat(shmid, NULL, 0);
    if (shmadd < 0) {
        perror("shmat");
        _exit(-1);
    }

    // print shared memory id
    printf("shared memory id: %d\n", shmid);

    //拷贝数据至共享内存区
    printf("copy data to shared-memory\n");
    bzero(shmadd, BUFSZ);  // 共享内存清空
    strcpy(shmadd, secret);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/GWDx/26/alice.c`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/GWDx/26/alice.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
