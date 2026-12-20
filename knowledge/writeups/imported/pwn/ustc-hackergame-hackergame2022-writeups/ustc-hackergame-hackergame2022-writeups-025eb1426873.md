# seccomp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CE1D9628B8E47AF`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/传达不到的文件/src/pwn/src/seccomp.c
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/传达不到的文件/src/pwn/src/seccomp.c
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  include  include  include  include

## Concept

include  include  include  include  include  include

## Objective

Use the documented seccomp script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- seccomp
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: seccomp

Run the documented seccomp script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

int install_seccomp() {
  int notify_fd;
  static unsigned char filter[] = {32,0,0,0,4,0,0,0,21,0,0,13,62,0,0,192,32,0,0,0,0,0,0,0,53,0,11,0,0,0,0,64,21,0,10,0,62,0,0,0,21,0,9,0,200,0,0,0,21,0,8,0,234,0,0,0,21,0,6,0,2,0,0,0,21,0,6,0,1,1,0,0,21,0,5,0,181,1,0,0,21,0,4,0,178,1,0,0,21,0,3,0,134,0,0,0,21,0,2,0,48,1,0,0,6,0,0,0,0,0,255,127,6,0,0,0,0,0,192,127,6,0,0,0,0,0,0,0};
  struct prog {
    unsigned short len;
    unsigned char *filter;
  } rule = {
    .len = sizeof(filter) >> 3,
    .filter = filter
  };
  if(prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0) < 0) { perror("prctl(PR_SET_NO_NEW_PRIVS)"); exit(2); }
  if((notify_fd = syscall(SYS_seccomp,SECCOMP_SET_MODE_FILTER,SECCOMP_FILTER_FLAG_NEW_LISTENER,&rule)) < 0) { perror("seccomp(SECCOMP_SET_MODE_FILTER)"); exit(2); }
  return notify_fd;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/传达不到的文件/src/pwn/src/seccomp.c`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/传达不到的文件/src/pwn/src/seccomp.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
