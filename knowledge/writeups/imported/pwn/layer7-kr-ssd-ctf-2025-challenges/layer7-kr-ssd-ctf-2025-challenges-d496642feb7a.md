# bot cake

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A7C505B1E18C43FD`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: PWN/bot_cake/exploit/README.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/PWN/bot_cake/exploit/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

이 문제에는 한 개의 숨겨진 함수를 포함한 4개의 함수와 종료 기능이 있습니다. note challenge의 형식을 띄고 있습니다. 인덱스는 0 이상 32 미만으로 관리하고 있으며 oob는 발생하지 않고, stack, heap based overflow도 발생하지 않습니다. 이 문제에 edit 함수가 없기 때문에 tcache poisoning을 위해 다른 방법을 강구해야 합니다. 이 문제의 제목에서 house of botcake 기법을 떠올릴 수 있습니다. 기법에 대한 설명은 how2heap의 poc 코드로 대체하겠습니다. house of botcake를 위해서는 두 가지 크기의 청크를 할당받을 수 있어야 합니다. 이 문제에서 청크의 크기를 아래와 같이 설정하고 있습니다.

## Concept

UAF, DFB, tcache poisoning, house of botcake

## Objective

Reproduce the documented solution for bot cake and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup
- Writeup (command 2)
- Writeup (command 3)

## Tools

python, pwntools

## Phases

### analysis: Writeup

이 문제에는 한 개의 숨겨진 함수를 포함한 4개의 함수와 종료 기능이 있습니다. note challenge의 형식을 띄고 있습니다. 인덱스는 0 이상 32 미만으로 관리하고 있으며 oob는 발생하지 않고, stack, heap based overflow도 발생하지 않습니다. 이 문제에 edit 함수가 없기 때문에 tcache poisoning을 위해 다른 방법을 강구해야 합니다. 이 문제의 제목에서 house of botcake 기법을 떠올릴 수 있습니다. 기법에 대한 설명은 how2heap의 poc 코드로 대체하겠습니다. house of botcake를 위해서는 두 가지 크기의 청크를 할당받을 수 있어야 합니다. 이 문제에서 청크의 크기를 아래와 같이 설정하고 있습니다.

```bash
Arch:       amd64-64-little
    RELRO:      Full RELRO
    Stack:      Canary found
    NX:         NX enabled
    PIE:        PIE enabled
    SHSTK:      Enabled
    IBT:        Enabled
```

### analysis: Writeup (command 2)

이 문제에는 한 개의 숨겨진 함수를 포함한 4개의 함수와 종료 기능이 있습니다. note challenge의 형식을 띄고 있습니다. 인덱스는 0 이상 32 미만으로 관리하고 있으며 oob는 발생하지 않고, stack, heap based overflow도 발생하지 않습니다. 이 문제에 edit 함수가 없기 때문에 tcache poisoning을 위해 다른 방법을 강구해야 합니다. 이 문제의 제목에서 house of botcake 기법을 떠올릴 수 있습니다. 기법에 대한 설명은 how2heap의 poc 코드로 대체하겠습니다. house of botcake를 위해서는 두 가지 크기의 청크를 할당받을 수 있어야 합니다. 이 문제에서 청크의 크기를 아래와 같이 설정하고 있습니다.

```c
void create(){
    unsigned int idx = 0;
    int n = 0;
    char buf[0x204], buf2[0x204];
    char * ptr = NULL;
    memset(buf, 0, sizeof(buf));
    memset(buf2, 0, sizeof(buf2));
    printf("index : ");
    scanf("%u", &idx);
    if(idx >= 0x20){
        puts("Nope");
        return;
    }

    printf("name of food : ");
    read(0, buf, 0xf0);

    n = snprintf(buf2, 0x100, "bot_cake submit food name : %s", buf);
    if(n < 0){
        puts("Oops");
        return;
    }

    if(foods[idx] != NULL) free(foods[idx]);
    ptr = malloc(n < 0x100 ? 0x100 : n);
    if(ptr == NULL){
        puts("Oops");
        return;
    }

    if(!strncmp(buf, "cake", 4)){
        puts("You don't give cake");
        return;
    }

    foods[idx] = ptr;

    memcpy(ptr, buf2, n + 1);
}
```

### analysis: Writeup (command 3)

이 문제에는 한 개의 숨겨진 함수를 포함한 4개의 함수와 종료 기능이 있습니다. note challenge의 형식을 띄고 있습니다. 인덱스는 0 이상 32 미만으로 관리하고 있으며 oob는 발생하지 않고, stack, heap based overflow도 발생하지 않습니다. 이 문제에 edit 함수가 없기 때문에 tcache poisoning을 위해 다른 방법을 강구해야 합니다. 이 문제의 제목에서 house of botcake 기법을 떠올릴 수 있습니다. 기법에 대한 설명은 how2heap의 poc 코드로 대체하겠습니다. house of botcake를 위해서는 두 가지 크기의 청크를 할당받을 수 있어야 합니다. 이 문제에서 청크의 크기를 아래와 같이 설정하고 있습니다.

```c
n = snprintf(buf2, 0x100, "bot_cake submit food name : %s", buf);
ptr = malloc(n < 0x100 ? 0x100 : n);
```

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `PWN/bot_cake/exploit/README.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/PWN/bot_cake/exploit/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
