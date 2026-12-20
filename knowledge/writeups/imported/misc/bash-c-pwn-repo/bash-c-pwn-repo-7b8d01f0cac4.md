# 通过调试解释fastbin中的UAF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A59D337CFA11847D`
> Repository: bash-c/pwn_repo
> Original path: pwnable_hacknote/fastbin_uaf.md
> Source: https://github.com/bash-c/pwn_repo/blob/871b9ed5a7e0152b70964f2d55e511bb80a76377/pwnable_hacknote/fastbin_uaf.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

ptmalloc2的基本知识，如chunk，bin，fastbin，prev_size，size等，重点是下图： 有几点需要注意： 1. prev_size块在前一chunk不为空时，是前一chunk的data区 2. malloc返回的是user data开始的地址，32位下，也即是chunk的起始地址+8(prev_size + size) 3. chunk的实际大小=malloc的参数+8（32位下）

## Concept

ptmalloc2的基本知识，如chunk，bin，fastbin，prev_size，size等，重点是下图： 有几点需要注意： 1. prev_size块在前一chunk不为空时，是前一chunk的data区 2. malloc返回的是user data开始的地址，32位下，也即是chunk的起始地址+8(prev_size + size) 3. chunk的实际大小=malloc的参数+8（32位下）

## Objective

Reproduce the documented solution for 通过调试解释fastbin中的UAF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 什么是UAF
- pwnable.tw_hacknote

## Tools

python, pwntools, gdb, checksec, file

## Phases

### analysis: 什么是UAF

也就是说，当free一个指针，但并没有将其置为null时，就可以通过修改这个指针的指向来搞事情了。 在fastbin中，free的chunk并不会与其他的空闲块合并也不会很快将其还给系统内核，系统希望供下一次申请内存的操作使用，写一个demo很容易就能发现。 具体怎么用呢？以pwnable.tw的hacknote这道题目为例展开分析

```c
pwnable_hacknote [master] cat demo.c 
/* gcc demo.c -o demo */
#include 
#include 

int main()
{
	char *p1 = (char *)malloc(0x10);
	printf("p1 -> %p\n", p1);
	free(p1);
	char *p2 = (char *)malloc(0x10);
	printf("p2 -> %p\n", p2);

	return 0;
}
pwnable_hacknote [master] ./demo 
p1 -> 0x55bcd54ea010
p2 -> 0x55bcd54ea010
pwnable_hacknote [master]
```

### analysis: pwnable.tw_hacknote

保护机制 32位动态链接的程序，开启了栈溢出保护和NX，在栈的利用上就造成了困难 程序流程 通过运行程序结合IDA分析程序流程，很容易得出程序有添加，删除，打印note三个功能，其中添加最多添加5个note，note的数据结构如下： 这里简单介绍一下如何在IDA中恢复结构体，我习惯使用添加local types的方法。 识别出结构体的形式后，IDA中使用快捷键shift + F1切换到Local Types界面，insert键插入，输入结构体定义，点击OK添加，如下图： shift + F9，切换到Structures界面，insert键插入，点击Add standerd structure，在弹出的窗口中拖到最下边找到我们插入的结构体，选中点击OK，如下图： 切换到结构体所在的位置，y设置变量类型，如下图： 伪代码页重新F5，就能看到修复好结构体的高度还原的伪代码了，下边是修复前后的对比图 这样每个note在内存中的布局如下： note_chunk中的prev_size和size为chunk的meta data，记录了chunk的一些信息，\*print和\*content为两个指针

```c
struct NODE
{
	void (*print)(struct NODE *);
	char *content;
}
```

**Expected:** pwnable_hacknote [master●●] cat ~/pwndbg/check.sh 
#!/usr/bin/env bash

checksec $1
file $1
pwnable_hacknote [master●●] check hacknote 
[*] '/home/m4x/pwn_repo/pwnable_hacknote/hacknote'
    Arch:     i386-32-little
    RELRO:    Partial RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      No PIE (0x8048000)
hacknote: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked, interpreter /lib/ld-linux.so.2, for GNU/Linux 2.6.32, BuildID[sha1]=a32de99816727a2ffa1fe5f4a324238b2d59a606, stripped

## Source

- Repository: `bash-c/pwn_repo`
- Path: `pwnable_hacknote/fastbin_uaf.md`
- Commit: `871b9ed5a7e0152b70964f2d55e511bb80a76377`
- URL: https://github.com/bash-c/pwn_repo/blob/871b9ed5a7e0152b70964f2d55e511bb80a76377/pwnable_hacknote/fastbin_uaf.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
