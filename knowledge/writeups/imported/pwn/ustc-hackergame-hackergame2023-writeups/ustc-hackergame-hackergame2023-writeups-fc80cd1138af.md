# why open flag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F54C2ABDEE5478BC`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/yezhiyi9670/why-open-flag/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/why-open-flag/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

首先搜索，知道 LD_PRELOAD 是什么。 LD_PRELOAD是Linux/Unix系统的一个环境变量，它可以影响程序的运行时的链接，它允许在程序运行前定义优先加载的动态链接库。通过这个环境变量，可以在主程序和其动态链接库的中间加载别的动态链接库，甚至覆盖系统的函数库。 也就是让程序优先使用自定义的动态链接库，覆盖系统的函数。看一下附件中的 lib.c，果真如此。lib.c 覆盖了包括 freopen fopen open openat 在内的函数，还禁用了 system execl 等函数阻止程序通过调用外部程序绕开限制。 但是等等，动态链接？ 哦... 好的，已经结束力！

## Concept

首先搜索，知道 LD_PRELOAD 是什么。 LD_PRELOAD是Linux/Unix系统的一个环境变量，它可以影响程序的运行时的链接，它允许在程序运行前定义优先加载的动态链接库。通过这个环境变量，可以在主程序和其动态链接库的中间加载别的动态链接库，甚至覆盖系统的函数库。 也就是让程序优先使用自定义的动态链接库，覆盖系统的函数。看一下附件中的 lib.c，果真如此。lib.c 覆盖了包括 freopen fopen open openat 在内的函数，还禁用了 system execl 等函数阻止程序通过调用外部程序绕开限制。 但是等等，动态链接？ 哦... 好的，已经结束力！

## Objective

Reproduce the documented solution for why open flag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- LD_PRELOAD
- LD_PRELOAD (command 2)

## Tools

file

## Phases

### analysis: LD_PRELOAD

首先搜索，知道 LD_PRELOAD 是什么。 LD_PRELOAD是Linux/Unix系统的一个环境变量，它可以影响程序的运行时的链接，它允许在程序运行前定义优先加载的动态链接库。通过这个环境变量，可以在主程序和其动态链接库的中间加载别的动态链接库，甚至覆盖系统的函数库。 也就是让程序优先使用自定义的动态链接库，覆盖系统的函数。看一下附件中的 lib.c，果真如此。lib.c 覆盖了包括 freopen fopen open openat 在内的函数，还禁用了 system execl 等函数阻止程序通过调用外部程序绕开限制。 但是等等，动态链接？ 哦... 好的，已经结束力！

```cpp
#include 
#include 

char buf[2048];

int main(int argc, char **argv) {
    FILE *fp = fopen("/flag", "r");
    fgets(buf, 2048, fp);
    printf("%s\n", buf);
}
```

### analysis: LD_PRELOAD (command 2)

首先搜索，知道 LD_PRELOAD 是什么。 LD_PRELOAD是Linux/Unix系统的一个环境变量，它可以影响程序的运行时的链接，它允许在程序运行前定义优先加载的动态链接库。通过这个环境变量，可以在主程序和其动态链接库的中间加载别的动态链接库，甚至覆盖系统的函数库。 也就是让程序优先使用自定义的动态链接库，覆盖系统的函数。看一下附件中的 lib.c，果真如此。lib.c 覆盖了包括 freopen fopen open openat 在内的函数，还禁用了 system execl 等函数阻止程序通过调用外部程序绕开限制。 但是等等，动态链接？ 哦... 好的，已经结束力！

```bash
gcc --static main.c -o main # 静态链接
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/yezhiyi9670/why-open-flag/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/why-open-flag/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
