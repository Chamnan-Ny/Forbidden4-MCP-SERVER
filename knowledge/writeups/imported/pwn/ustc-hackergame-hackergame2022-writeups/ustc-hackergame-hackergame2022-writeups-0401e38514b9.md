# 看不见的彼方

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7501956DD0A86208`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/看不见的彼方/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/看不见的彼方/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：300 虽然看见的是同一片天空（指运行在同一个 kernel 上），脚踏着的是同一块土地（指使用同一个用户执行），他们之间却再也无法见到彼此——因为那名为 chroot(2) 的牢笼，他们再也无法相见。为了不让他们私下串通，魔王甚至用 seccomp(2)，把他们调用与 socket 相关的和调试相关的系统调用的权利也剥夺了去。 但即使无法看到对方所在的彼方，他们相信，他们的心意仍然是相通的。即使心处 chroot(2) 的牢笼，身缚 seccomp(2) 的锁链，他们仍然可以将自己想表达的话传达给对方。 你需要上传两个 x86_64 架构的 Linux 程序。为了方便描述，我们称之为 Alice 和 Bob。两个程序会在独立的 chroot 环境中运行。 在 Alice 的环境中，secret 存储在 /secret 中，可以直接读取，但是 Alice 的标准输出和标准错误会被直接丢弃；在 Bob 的环境中，没有 flag，但是 Bob 的标准输出和标准错误会被返回到网页中。/secret 的内容每次运行都会随机生成，仅当 Bob 的标准输出输出与 Alice 的 /secret 内容相同的情况下，你才能够获得 flag。 执行环境为 Debian 11，两个程序文件合计大小需要在 10M 以下，最长允许运行十秒。特别地，如果你看到 "Failed to execute program." 或其他类似错误，那么说明你的程序需要的运行时库可能在环境中不存在，你需要想办法在满足大小限制的前提下让你的程序能够顺利运行。 构建环境相关的 Docker

## Concept

题目分类：binary 题目分值：300 虽然看见的是同一片天空（指运行在同一个 kernel 上），脚踏着的是同一块土地（指使用同一个用户执行），他们之间却再也无法见到彼此——因为那名为 chroot(2) 的牢笼，他们再也无法相见。为了不让他们私下串通，魔王甚至用 seccomp(2)，把他们调用与 socket 相关的和调试相关的系统调用的权利也剥夺了去。 但即使无法看到对方所在的彼方，他们相信，他们的心意仍然是相通的。即使心处 chroot(2) 的牢笼，身缚 seccomp(2) 的锁链，他们仍然可以将自己想表达的话传达给对方。 你需要上传两个 x86_64 架构的 Linux 程序。为了方便描述，我们称之为 Alice 和 Bob。两个程序会在独立的 chroot 环境中运行。 在 Alice 的环境中，secret 存储在 /secret 中，可以直接读取，但是 Alice 的标准输出和标准错误会被直接丢弃；在 Bob 的环境中，没有 flag，但是 Bob 的标准输出和标准错误会被返回到网页中。/secret 的内容每次运行都会随机生成，仅当 Bob 的标准输出输出与 Alice 的 /secret 内容相同的情况下，你才能够获得 flag。 执行环境为 Debian 11，两个程序文件合计大小需要在 10M 以下，最长允许运行十秒。特别地，如果你看到 "Failed to execute program." 或其他类似错误，那么说明你的程序需要的运行时库可能在环境中不存在，你需要想办法在满足大小限制的前提下让你的程序能够顺利运行。 构建环境相关的 Docker

## Objective

Reproduce the documented solution for 看不见的彼方 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 容器：比 chroot 更好的隔离
- 信号 101
- 信号 101 (command 2)
- 信号 101 (command 3)

## Tools

python, file, docker

## Phases

### analysis: 容器：比 chroot 更好的隔离

作为安全性用途，chroot(2) 是不够的，如何更好的做轻量级的进程隔离？对于这个问题，不同的类 UNIX 操作系统给出了不同的方法，例如 FreeBSD 的方案是用 jail(8) 来做更严格的隔离，而 Linux 的方案则是 namespaces(7)： A namespace wraps a global system resource in an abstraction that makes it appear to the processes within the namespace that they have their own isolated instance of the global resource. Changes to the global resource are visible to other processes that are members of the namespace, but are invisible to other processes. One use of namespaces is to implement container

Documented artifact:
Namespace Flag            Page                  Isolates
       Cgroup    CLONE_NEWCGROUP cgroup_namespaces(7)  Cgroup root directory
       IPC       CLONE_NEWIPC    ipc_namespaces(7)     System V IPC, POSIX
                                                       message queues
       Network   CLONE_NEWNET    network_namespaces(7) Network devices, stacks,
                                                       ports, etc.
       Mount     CLONE_NEWNS     mount_namespaces(7)   Mount points
       PID       CLONE_NEWPID    pid_namespaces(7)     Process IDs
       Time      CLONE_NEWTIME   time_namespaces(7)    Boot and monotonic clocks
       User      CLONE_NEWUSER   user_namespaces(7)    User and group IDs
       UTS       CLONE_NEWUTS    uts_namespaces(7)     Hostname and NIS domain
                                                       name

### analysis: 信号 101

信号可能是作为普通 Unix-like 用户最常使用的 IPC 工具：当我们在终端中按下 Ctrl + C，想关掉一个程序时，对应给程序的信号就是 SIGINT；程序出现内存访问问题，「段错误」崩溃的时候，它收到的信号就是 SIGSEGV；我们想无论如何杀死一个进程，用 kill -9 的时候，给程序的信号就是 SIGKILL。关于信号，signal(7) 中有详细的介绍。 我们可以用命令行工具 kill(1) 向进程发送指定的信号： 在编程实现的时候，我们可以用 kill(2) 发送信号： （并且从 kill(2) 的文档，我们可以知道，特权进程可以发信号，相同用户之间的进程也可以互相发信号） 而进程怎么处理收到的信号呢？最简单的方法是用 signal(2)（这是 ANSI C 的标准库函数），不过文档里面也写了： WARNING: the behavior of signal() varies across UNIX versions, and has also varied historically across different versions of Linux. Avoi

```c
#include 

int main(void) {
    kill(12345, SIGUSR2);  // error handling omitted
    return 0;
}
```

**Expected:** $ kill -SIGUSR2 12345

### analysis: 信号 101 (command 2)

信号可能是作为普通 Unix-like 用户最常使用的 IPC 工具：当我们在终端中按下 Ctrl + C，想关掉一个程序时，对应给程序的信号就是 SIGINT；程序出现内存访问问题，「段错误」崩溃的时候，它收到的信号就是 SIGSEGV；我们想无论如何杀死一个进程，用 kill -9 的时候，给程序的信号就是 SIGKILL。关于信号，signal(7) 中有详细的介绍。 我们可以用命令行工具 kill(1) 向进程发送指定的信号： 在编程实现的时候，我们可以用 kill(2) 发送信号： （并且从 kill(2) 的文档，我们可以知道，特权进程可以发信号，相同用户之间的进程也可以互相发信号） 而进程怎么处理收到的信号呢？最简单的方法是用 signal(2)（这是 ANSI C 的标准库函数），不过文档里面也写了： WARNING: the behavior of signal() varies across UNIX versions, and has also varied historically across different versions of Linux. Avoi

```c
#include 
#include 
#include 

void handler(int signo, siginfo_t *info, void *context) {
    // According to signal-safety(7)
    // printf(), putchar(), etc. is not safe to use in signal handler
    char msg[] = "I'm exiting now!\n";
    write(STDOUT_FILENO, msg, sizeof(msg));
    _exit(0);  // Well exit() is also not safe...
}

int main(void) {
    printf("My PID: %d\n", getpid());

    struct sigaction act = { 0 };
    act.sa_sigaction = &handler;
    sigaction(SIGUSR2, &act, NULL);

    sleep(3600);

    return 0;
}
```

**Expected:** $ kill -SIGUSR2 12345

### analysis: 信号 101 (command 3)

信号可能是作为普通 Unix-like 用户最常使用的 IPC 工具：当我们在终端中按下 Ctrl + C，想关掉一个程序时，对应给程序的信号就是 SIGINT；程序出现内存访问问题，「段错误」崩溃的时候，它收到的信号就是 SIGSEGV；我们想无论如何杀死一个进程，用 kill -9 的时候，给程序的信号就是 SIGKILL。关于信号，signal(7) 中有详细的介绍。 我们可以用命令行工具 kill(1) 向进程发送指定的信号： 在编程实现的时候，我们可以用 kill(2) 发送信号： （并且从 kill(2) 的文档，我们可以知道，特权进程可以发信号，相同用户之间的进程也可以互相发信号） 而进程怎么处理收到的信号呢？最简单的方法是用 signal(2)（这是 ANSI C 的标准库函数），不过文档里面也写了： WARNING: the behavior of signal() varies across UNIX versions, and has also varied historically across different versions of Linux. Avoi

```bash
./a.out &
My PID: 1597202
kill -SIGUSR2 1597202
I'm exiting now!
jobs
[1]+  Done                    ./a.out
```

**Expected:** $ kill -SIGUSR2 12345

### analysis: 使用信号

Alice 和 Bob 间要使用信号沟通，首先需要知道对方的 PID。坏消息是，我们的环境里面没有 /proc，没法直接遍历来得到 PID；好消息是，题目环境在容器里面运行，我们提交的程序的 PID 都很小（这一点也可以自己 getpid() 验证），所以完全可以小范围枚举。 这一阶段的 protocol 如下：Alice 向 PID 2 - 19 的进程发送信号，Bob 收到对应信号后记录 Alice 的 PID 并向发送信号的 PID 返回信号。Alice 收到返回的信号后也记录 Bob 的 PID。 这里，发送信号人的 PID 的信息在 handler 的 siginfo_t *info 里面（info->si_pid，需要设置 SA_SIGINFO 这个 flag 来让 handler 接受三个参数）。让我们来试一下： Alice: Bob: 验证可以得到 Bob 成功获得了 Alice 的 PID。接下来就可以传递 secret 了。可能有人会问：信号还能居然带数据发送吗？答案是可以的：siginfo_t 这个结构体里面有这个元素： 普通的 kill(2) 当然无法承载更多的

```c
#include 
#include 
#include 
#include 

// async-signal safe variable type
volatile sig_atomic_t receiver = -1;

void handler(int signo, siginfo_t *info, void *context) {
    receiver = info->si_pid;
}

int main(void) {
    // sleep a while for Bob to be ready
    sleep(1);
    int pid = getpid();
    struct sigaction sa;
    sa.sa_sigaction = handler;
    sa.sa_flags = SA_SIGINFO;  // required if we use siginfo_t *info
    if (sigaction(SIGUSR2, &sa, NULL) == -1) {
        perror("sigaction");
        exit(-1);
    }
    for (int i = 2; i < 20; i++) {
        if (i == pid) {
            // don't send signal to myself
            continue;
        }
        int _ = kill(i, SIGUSR2);
        if (_) {
            printf("sending sig to %d failed", i);
            perror("kill");
        }
    }
    return 0;
}
```

### analysis: 使用信号 (command 2)

Alice 和 Bob 间要使用信号沟通，首先需要知道对方的 PID。坏消息是，我们的环境里面没有 /proc，没法直接遍历来得到 PID；好消息是，题目环境在容器里面运行，我们提交的程序的 PID 都很小（这一点也可以自己 getpid() 验证），所以完全可以小范围枚举。 这一阶段的 protocol 如下：Alice 向 PID 2 - 19 的进程发送信号，Bob 收到对应信号后记录 Alice 的 PID 并向发送信号的 PID 返回信号。Alice 收到返回的信号后也记录 Bob 的 PID。 这里，发送信号人的 PID 的信息在 handler 的 siginfo_t *info 里面（info->si_pid，需要设置 SA_SIGINFO 这个 flag 来让 handler 接受三个参数）。让我们来试一下： Alice: Bob: 验证可以得到 Bob 成功获得了 Alice 的 PID。接下来就可以传递 secret 了。可能有人会问：信号还能居然带数据发送吗？答案是可以的：siginfo_t 这个结构体里面有这个元素： 普通的 kill(2) 当然无法承载更多的

```c
#include 
#include 
#include 
#include 

void handler(int signo, siginfo_t *info, void *context) {
    char buf[4] = {};
    kill(info->si_pid, SIGUSR2);
    buf[0] = info->si_pid / 10 + '0';
    buf[1] = info->si_pid % 10 + '0';
    buf[2] = '\n';
    write(STDERR_FILENO, buf, 3);
    _exit(0);
}

int main(void) {
    fprintf(stderr, "%d\n", getpid());
    struct sigaction sa;
    sa.sa_sigaction = handler;
    sa.sa_flags = SA_SIGINFO;
    if (sigaction(SIGUSR2, &sa, NULL) == -1) {
        perror("sigaction");
    }
    sleep(5);
    return 0;
}
```

### analysis: 使用信号 (command 3)

Alice 和 Bob 间要使用信号沟通，首先需要知道对方的 PID。坏消息是，我们的环境里面没有 /proc，没法直接遍历来得到 PID；好消息是，题目环境在容器里面运行，我们提交的程序的 PID 都很小（这一点也可以自己 getpid() 验证），所以完全可以小范围枚举。 这一阶段的 protocol 如下：Alice 向 PID 2 - 19 的进程发送信号，Bob 收到对应信号后记录 Alice 的 PID 并向发送信号的 PID 返回信号。Alice 收到返回的信号后也记录 Bob 的 PID。 这里，发送信号人的 PID 的信息在 handler 的 siginfo_t *info 里面（info->si_pid，需要设置 SA_SIGINFO 这个 flag 来让 handler 接受三个参数）。让我们来试一下： Alice: Bob: 验证可以得到 Bob 成功获得了 Alice 的 PID。接下来就可以传递 secret 了。可能有人会问：信号还能居然带数据发送吗？答案是可以的：siginfo_t 这个结构体里面有这个元素： 普通的 kill(2) 当然无法承载更多的

```c
union sigval si_value; /* Signal value */
```

### analysis: 更好的方案

以上的代码，大部分情况下已经可以拿到 flag 了，但是有一个潜在的问题：如何确认 usleep() 的时长是恰当的？ 如果两次发送期间时间太短，上一个信号事件还没处理，那么就会导致上一个事件的信号被覆盖掉（"Standard signals do not queue."）。如果我们把 usleep() 去掉的话，就能观测到这样的问题： 对于这样的场景，更好的解决方法是使用 POSIX 实时信号（real-time signals）。Real-time signals 好处都有啥？signal(7) 对此有介绍： Real-time signals are distinguished by the following: 1. Multiple instances of real-time signals can be queued. By contrast, if multiple instances of a standard signal are delivered while that signal is currently blocked, then only one inst

Documented artifact:
验证失败。预期值为 3be6763437f377147abb6dfa56c282c96437bb01d92af13099cbcff77393e995
A 中的 /secret 每次执行都会重新生成，请再接再厉。

stdout (原始标准输出，前 8192 个字节，以 Python bytes 格式显示):
b'36437f37714f56c94319209ff7e95'
stderr (原始标准错误，前 8192 个字节，以 Python bytes 格式显示):
b'9\n08\n'

### analysis: 更好的方案 (command 2)

以上的代码，大部分情况下已经可以拿到 flag 了，但是有一个潜在的问题：如何确认 usleep() 的时长是恰当的？ 如果两次发送期间时间太短，上一个信号事件还没处理，那么就会导致上一个事件的信号被覆盖掉（"Standard signals do not queue."）。如果我们把 usleep() 去掉的话，就能观测到这样的问题： 对于这样的场景，更好的解决方法是使用 POSIX 实时信号（real-time signals）。Real-time signals 好处都有啥？signal(7) 对此有介绍： Real-time signals are distinguished by the following: 1. Multiple instances of real-time signals can be queued. By contrast, if multiple instances of a standard signal are delivered while that signal is currently blocked, then only one inst

```bash
ulimit -i
191392
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/看不见的彼方/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/看不见的彼方/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
