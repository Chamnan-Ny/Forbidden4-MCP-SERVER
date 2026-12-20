# 为什么要打开 /flag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-24CD7BBA3460D88C`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/为什么要打开 flag 😡/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/为什么要打开%20flag%20😡/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：LD_PRELOAD, love!（200）+ 都是 seccomp 的错（250） 至少见一面让我当面道歉好吗？😭我也吓了一跳，没想到事情会演变成那个样子……😭所以我想好好说明一下😭我要是知道就会阻止它们的，但是明明文件描述符都已经关闭了突然间开始 open()😭没能阻止大家真是对不起……😭你在生气对吧……😭我想你生气也是当然的😭但是请你相信我。/flag，本来没有在我们的预定打开的文件里的😭真的很对不起😭我答应你再也不会随意打开文件了😭我会让各个函数保证再也不打开这个文件😭能不能稍微谈一谈？😭我真的把这里的一切看得非常重要😭所以说，擅自打开 /flag 的时候我和你一样难过😭我希望你能明白我的心情😭拜托了。我哪里都会去的😭我也会好好跟你说明我不得不这么做的理由😭我想如果你能见我一面，你就一定能明白的😭我是你的同伴😭我好想见你😭 挽留失败后，她决定在程序启动时做些手脚，让所有访问 /flag 的请求都以某种方式变成打开 /fakeflag 的请求。 「我不会再打开 /flag 了」。真的吗？ 题目附件下载（第二小题需要 Linux kernel >= 5.9）

## Concept

题目分类：binary 题目分值：LD_PRELOAD, love!（200）+ 都是 seccomp 的错（250） 至少见一面让我当面道歉好吗？😭我也吓了一跳，没想到事情会演变成那个样子……😭所以我想好好说明一下😭我要是知道就会阻止它们的，但是明明文件描述符都已经关闭了突然间开始 open()😭没能阻止大家真是对不起……😭你在生气对吧……😭我想你生气也是当然的😭但是请你相信我。/flag，本来没有在我们的预定打开的文件里的😭真的很对不起😭我答应你再也不会随意打开文件了😭我会让各个函数保证再也不打开这个文件😭能不能稍微谈一谈？😭我真的把这里的一切看得非常重要😭所以说，擅自打开 /flag 的时候我和你一样难过😭我希望你能明白我的心情😭拜托了。我哪里都会去的😭我也会好好跟你说明我不得不这么做的理由😭我想如果你能见我一面，你就一定能明白的😭我是你的同伴😭我好想见你😭 挽留失败后，她决定在程序启动时做些手脚，让所有访问 /flag 的请求都以某种方式变成打开 /fakeflag 的请求。 「我不会再打开 /flag 了」。真的吗？ 题目附件下载（第二小题需要 Linux kernel >= 5.9）

## Objective

Reproduce the documented solution for 为什么要打开 /flag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- LD_PRELOAD
- LD_PRELOAD` (command 2)
- LD_PRELOAD` (command 3)
- Seccomp User Notify

## Tools

file

## Phases

### analysis: `LD_PRELOAD`

在动态链接的程序执行之前，动态链接器（ld.so 或者 ld-linux.so）会处理 LD_PRELOAD 环境变量。具体的动态链接器可以通过 ldd 观察到： ld-linux.so 甚至可以直接执行： 以上 LD_PRELOAD 的细节也可以在 man ld.so 中找到。既然 ld.so 会加载加了私货的库，那么两种思路是： 1. 既然动态链接器要动手脚，那我静态链接不就行了？ 2. 就算动态链接，那我直接 syscall 汇编，不调你的库不就行了？ 前者相对简单很多，写一个读 /flag 的 C 程序，然后直接： 就成了。如果嫌太大，那就和 musl 静态链接（musl-gcc -static your_program.c）。注意和 musl 动态链接是不行的，运行的时候动态链接器找不到 musl，会抱怨 No such file or directory。后者的话，因为 syscall() 这个函数也被 ban 了，所以得手写汇编（以下是直接拿去年「杯窗鹅影」的题解改的）： 当然了，如果能找到 lib.c 没有考虑到的地方，然后读 /flag，我想也是完全可行的。

```bash
ldd a.out
	linux-vdso.so.1 (0x00007fff757a3000)
	libc.so.6 => /usr/lib/libc.so.6 (0x00007fbf61331000)
	/lib64/ld-linux-x86-64.so.2 => /usr/lib64/ld-linux-x86-64.so.2 (0x00007fbf61565000)
```

### analysis: `LD_PRELOAD` (command 2)

在动态链接的程序执行之前，动态链接器（ld.so 或者 ld-linux.so）会处理 LD_PRELOAD 环境变量。具体的动态链接器可以通过 ldd 观察到： ld-linux.so 甚至可以直接执行： 以上 LD_PRELOAD 的细节也可以在 man ld.so 中找到。既然 ld.so 会加载加了私货的库，那么两种思路是： 1. 既然动态链接器要动手脚，那我静态链接不就行了？ 2. 就算动态链接，那我直接 syscall 汇编，不调你的库不就行了？ 前者相对简单很多，写一个读 /flag 的 C 程序，然后直接： 就成了。如果嫌太大，那就和 musl 静态链接（musl-gcc -static your_program.c）。注意和 musl 动态链接是不行的，运行的时候动态链接器找不到 musl，会抱怨 No such file or directory。后者的话，因为 syscall() 这个函数也被 ban 了，所以得手写汇编（以下是直接拿去年「杯窗鹅影」的题解改的）： 当然了，如果能找到 lib.c 没有考虑到的地方，然后读 /flag，我想也是完全可行的。

```bash
/lib64/ld-linux-x86-64.so.2 --help
Usage: /lib64/ld-linux-x86-64.so.2 [OPTION]... EXECUTABLE-FILE [ARGS-FOR-PROGRAM...]
You have invoked 'ld.so', the program interpreter for dynamically-linked
ELF programs.  Usually, the program interpreter is invoked automatically
when a dynamically-linked executable is started.

You may invoke the program interpreter program directly from the command
line to load and run an ELF executable file; this is like executing that
file itself, but always uses the program interpreter you invoked,
instead of the program interpreter specified in the executable file you
run.  Invoking the program interpreter directly provides access to
additional diagnostics, and changing the dynamic linker behavior without
setting environment variables (which would be inherited by subprocesses).

  --list                list all dependencies and how they are resolved
  --verify              verify that given object really is a dynamically linked
                        object we can handle
  --inhibit-cache       Do not use /etc/ld.so.cache
  --library-path PATH   use given PATH instead of content of the environment
                        variable LD_LIBRARY_PATH
  --glibc-hwcaps-prepend LIST
                        search glibc-hwcaps subdirectories in LIST
  --glibc-hwcaps-mask LIST
                        only search built-in subdirectories if in LIST
  --inhibit-rpath LIST  ignore RUNPATH and RPATH information in object names
                        in LIST
  --audit LIST          use objects named in LIST as auditors
  --preload LIST        preload objects named in LIST
  --argv0 STRING        set argv[0] to STRING before running
  --list-tunables       list all tunables with minimum and maximum values
  --list-diagnostics    list diagnostics information
  --help                display this help and exit
  --version             output version information and exit

This program interpreter self-identifies as: /usr/lib/ld-linux-x86-64.so.2

Shared library search path:
  (libraries located via /etc/ld.so.cache)
  /usr/lib (system search path)

Subdirectories of glibc-hwcaps directories, in priority order:
  x86-64-v4
  x86-64-v3 (supported, searched)
  x86-64-v2 (supported, searched)
```

### analysis: `LD_PRELOAD` (command 3)

在动态链接的程序执行之前，动态链接器（ld.so 或者 ld-linux.so）会处理 LD_PRELOAD 环境变量。具体的动态链接器可以通过 ldd 观察到： ld-linux.so 甚至可以直接执行： 以上 LD_PRELOAD 的细节也可以在 man ld.so 中找到。既然 ld.so 会加载加了私货的库，那么两种思路是： 1. 既然动态链接器要动手脚，那我静态链接不就行了？ 2. 就算动态链接，那我直接 syscall 汇编，不调你的库不就行了？ 前者相对简单很多，写一个读 /flag 的 C 程序，然后直接： 就成了。如果嫌太大，那就和 musl 静态链接（musl-gcc -static your_program.c）。注意和 musl 动态链接是不行的，运行的时候动态链接器找不到 musl，会抱怨 No such file or directory。后者的话，因为 syscall() 这个函数也被 ban 了，所以得手写汇编（以下是直接拿去年「杯窗鹅影」的题解改的）： 当然了，如果能找到 lib.c 没有考虑到的地方，然后读 /flag，我想也是完全可行的。

```bash
gcc -static your_program.c
```

### analysis: Seccomp User Notify

第二题需要看一段 Rust 代码，不过第一行就是： 所以可以先看一下这个 crate。其实解法甚至 README 里面就写了，但是就算没有看到，也可以注意到这个 crate 使用了 seccomp_unotify(2)（Seccomp user-space notification mechanism）。阅读手册可以注意到： 然后看一下这坨 Rust 代码，可以注意到在 main() 里： 这个 handler 的代码： 可以发现，这个 handler 首先会从被挂的程序内存读取 open() 或者 openat() 的路径，然后判断路径里面有没有 flag，如果有，就打开 /fakeflag，然后把这个 fd 塞回去，否则就允许这个系统调用继续执行。那么正如手册所言，存在 TOCTOU（Time Of Check, Time Of Use）的风险。怎么在它等系统调用的时候改内存呢？阅读手册的程序例子可以看到： 所以当一个线程在执行系统调用的时候，另一个线程并不会静止，这个时候，如果 supervisor 读到的是不在读 /flag，但是 check 之后，continue 之前另一个

```rust
// This source code modifies code from [greenhook crate](https://crates.io/crates/greenhook).
```

### analysis: Seccomp User Notify (command 2)

第二题需要看一段 Rust 代码，不过第一行就是： 所以可以先看一下这个 crate。其实解法甚至 README 里面就写了，但是就算没有看到，也可以注意到这个 crate 使用了 seccomp_unotify(2)（Seccomp user-space notification mechanism）。阅读手册可以注意到： 然后看一下这坨 Rust 代码，可以注意到在 main() 里： 这个 handler 的代码： 可以发现，这个 handler 首先会从被挂的程序内存读取 open() 或者 openat() 的路径，然后判断路径里面有没有 flag，如果有，就打开 /fakeflag，然后把这个 fd 塞回去，否则就允许这个系统调用继续执行。那么正如手册所言，存在 TOCTOU（Time Of Check, Time Of Use）的风险。怎么在它等系统调用的时候改内存呢？阅读手册的程序例子可以看到： 所以当一个线程在执行系统调用的时候，另一个线程并不会静止，这个时候，如果 supervisor 读到的是不在读 /flag，但是 check 之后，continue 之前另一个

Documented artifact:
..... Note that this mechanism is
explicitly **not** intended as a method implementing security policy;
see NOTES.

......

Design goals; use of SECCOMP_USER_NOTIF_FLAG_CONTINUE

    **Note well**: this mechanism must not be used to make security
    policy decisions about the system call, which would be inherently
    race-prone for reasons described next.

    ......

    ...... However, there is a time-of-check, time-of-use race
    here, since an attacker could exploit the interval of time where
    the target is blocked waiting on the "continue" response to do
    things such as rewriting the system call arguments.

    Note furthermore that a user-space notifier can be bypassed if
    the existing filters allow the use of seccomp(2) or prctl(2) to
    install a filter that returns an action value with a higher
    precedence than SECCOMP_RET_USER_NOTIF (see seccomp(2)).

    It should thus be absolutely clear that the seccomp user-space
    notification mec

### analysis: Seccomp User Notify (command 3)

第二题需要看一段 Rust 代码，不过第一行就是： 所以可以先看一下这个 crate。其实解法甚至 README 里面就写了，但是就算没有看到，也可以注意到这个 crate 使用了 seccomp_unotify(2)（Seccomp user-space notification mechanism）。阅读手册可以注意到： 然后看一下这坨 Rust 代码，可以注意到在 main() 里： 这个 handler 的代码： 可以发现，这个 handler 首先会从被挂的程序内存读取 open() 或者 openat() 的路径，然后判断路径里面有没有 flag，如果有，就打开 /fakeflag，然后把这个 fd 塞回去，否则就允许这个系统调用继续执行。那么正如手册所言，存在 TOCTOU（Time Of Check, Time Of Use）的风险。怎么在它等系统调用的时候改内存呢？阅读手册的程序例子可以看到： 所以当一个线程在执行系统调用的时候，另一个线程并不会静止，这个时候，如果 supervisor 读到的是不在读 /flag，但是 check 之后，continue 之前另一个

```rust
let mut supervisor = Supervisor::new(1).unwrap();
supervisor.insert_handler(ScmpSyscall::new("open"), |req| opening_handler(0, req));
supervisor.insert_handler(ScmpSyscall::new("openat"), |req| opening_handler(1, req));
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/为什么要打开 flag 😡/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/为什么要打开%20flag%20😡/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
