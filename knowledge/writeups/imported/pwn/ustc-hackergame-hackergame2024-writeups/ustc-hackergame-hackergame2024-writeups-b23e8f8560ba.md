# 新生赛上的零解题

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ACA692F062FB5F65`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/新生赛上的零解题/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/新生赛上的零解题/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：Canary Bypass（250）+ CET Bypass（200） 在做题时，你是否遇到过「本地和远程表现不一致」的情况？这种情况是由于 libc 版本、文件权限等不一致，还是其他原因导致的？ 「哈哈，新生赛真是太好玩了！」作为一名经验丰富的 CTF 选手，小 E 却沉迷于在新生赛中抢夺一血。 「怎么连基本的栈溢出都没人做了？不对，为什么远程读完输入后直接退出了？」小 E 皱起眉头，重新检查了题目附件的保护设置： 「后面这两项是什么意思，明明在本地能正常 getshell」，小 E 陷入了沉思。 本题有两个小题： 点击下方「打开/下载题目」按钮下载附件。其中 canary-bypass 对应第一小题，采用静态编译。cet-bypass 对应第二小题，Dockerfile 在附件中已经给出，使用 Intel Software Development Emulator 模拟运行，可以在 官网 下载最新的 SDE。 可以使用 nc {target_ip} 31335 或 这个链接 访问第一小题。 可以使用 nc {target_ip} 31337 或 这个链接 访问第二小题。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

## Concept

题目分类：binary 题目分值：Canary Bypass（250）+ CET Bypass（200） 在做题时，你是否遇到过「本地和远程表现不一致」的情况？这种情况是由于 libc 版本、文件权限等不一致，还是其他原因导致的？ 「哈哈，新生赛真是太好玩了！」作为一名经验丰富的 CTF 选手，小 E 却沉迷于在新生赛中抢夺一血。 「怎么连基本的栈溢出都没人做了？不对，为什么远程读完输入后直接退出了？」小 E 皱起眉头，重新检查了题目附件的保护设置： 「后面这两项是什么意思，明明在本地能正常 getshell」，小 E 陷入了沉思。 本题有两个小题： 点击下方「打开/下载题目」按钮下载附件。其中 canary-bypass 对应第一小题，采用静态编译。cet-bypass 对应第二小题，Dockerfile 在附件中已经给出，使用 Intel Software Development Emulator 模拟运行，可以在 官网 下载最新的 SDE。 可以使用 nc {target_ip} 31335 或 这个链接 访问第一小题。 可以使用 nc {target_ip} 31337 或 这个链接 访问第二小题。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

## Objective

Reproduce the documented solution for 新生赛上的零解题 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目描述
- Canary Bypass

## Tools

netcat, python, gdb, checksec

## Phases

### analysis: 题目描述

题目分类：binary 题目分值：Canary Bypass（250）+ CET Bypass（200） 在做题时，你是否遇到过「本地和远程表现不一致」的情况？这种情况是由于 libc 版本、文件权限等不一致，还是其他原因导致的？ 「哈哈，新生赛真是太好玩了！」作为一名经验丰富的 CTF 选手，小 E 却沉迷于在新生赛中抢夺一血。 「怎么连基本的栈溢出都没人做了？不对，为什么远程读完输入后直接退出了？」小 E 皱起眉头，重新检查了题目附件的保护设置： 「后面这两项是什么意思，明明在本地能正常 getshell」，小 E 陷入了沉思。 本题有两个小题： 点击下方「打开/下载题目」按钮下载附件。其中 canary-bypass 对应第一小题，采用静态编译。cet-bypass 对应第二小题，Dockerfile 在附件中已经给出，使用 Intel Software Development Emulator 模拟运行，可以在 官网 下载最新的 SDE。 可以使用 nc {target_ip} 31335 或 这个链接 访问第一小题。 可以使用 nc {target_ip} 31337

```bash
❯ checksec ./pwn
# ...
    SHSTK:      Enabled
    IBT:        Enabled
```

### exploitation: Canary Bypass

[!TIP] 第一小问的主要考察点为 CHOP，~~也算押中今年同时举行的另一场大型比赛的题目了🤣~~。 漏洞是 vuln 函数中的栈溢出，同时题目是静态编译不存在 PIE 保护，在常规情况下直接 ROP 就可以了。 但是又可以注意到源码中有一个简陋的返回地址篡改检查，使用 try-catch 异常处理模拟了影子栈功能： [!NOTE] 检查程序保护是可以看到 canary 的，但是在使用老版本的 g++ 编译时 throw 前不会检查 canary（在 gcc 12 后已经修复）： 来到利用，首先这类 try-catch 异常处理题目的常见打法是篡改 throw 所在函数的返回地址到目标 catch 块对应的 try 块中，例如本题 vuln 函数 throw 后默认情况下会返回到 0x402310（即对应 catch 块的 cxa_begin_catch 函数后，也可以借此打断点进行调试）并输出 "Hacker!"。但是若通过漏洞修改了 vuln 函数的返回地址为 0x401F0E + 1（即对应 banner 函数 try 块中的地址），则会进入对应 catch 块并打印 "Wh

```c
void vuln() {
    __asm__("mov r14, qword ptr [rbp + 8];"
            "mov temp_num, r14;");
    stack_buf[ssp++] = temp_num;
    size_t buf[2];

    for (int i = 0; i < 0x100 / sizeof(size_t); i++) {

        if (scanf("%lu", &temp_num) != 1) {
            while (getchar() != '\n' && getchar() != EOF)
                ;
            i--;
            continue;
        }

        if (temp_num == 0x31337) {
            break;
        }

        buf[i] = temp_num;
    }

    __asm__("mov r14, qword ptr [rbp + 8];"
            "mov temp_num, r14;");
    if (temp_num != stack_buf[ssp - 1])
        throw 1;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/新生赛上的零解题/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/新生赛上的零解题/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
