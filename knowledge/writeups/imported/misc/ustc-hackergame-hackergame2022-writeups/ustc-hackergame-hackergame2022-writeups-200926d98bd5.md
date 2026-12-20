# bob

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4A253D35B2DBF45`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/GWDx/26/bob.c
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/GWDx/26/bob.c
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

Use the documented bob script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- bob
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  define BUFSZ 512

**Expected:** The script's inputs and assumptions match the target.

### exploitation: bob

Run the documented bob script with challenge-specific values.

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

    //打开共享内存
    shmid = shmget(key, BUFSZ, IPC_CREAT | 0666);

    //映射
    shmadd = shmat(shmid, NULL, 0);

    //读共享内存区数据
    printf("%s", shmadd);

    //分离共享内存和当前进程
    ret = shmdt(shmadd);

    //删除共享内存
    shmctl(shmid, IPC_RMID, NULL);

    system("ipcs -m");  //查看共享内存

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/GWDx/26/bob.c`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/GWDx/26/bob.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
