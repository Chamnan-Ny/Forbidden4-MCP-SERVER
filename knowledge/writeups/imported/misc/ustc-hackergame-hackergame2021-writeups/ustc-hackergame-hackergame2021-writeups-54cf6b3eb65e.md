# 一石二鸟

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB26A8881CA5C341`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/cvhc/一石二鸟.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/cvhc/一石二鸟.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

完全不会 Haskell。程序功能看代码猜一下就是了，大概功能是： 1. 程序创建了一个长度 100 的数组（Vector），数组值初始化成 0； 2. 用户输入一个 index 和一个 value，然后 Vector 中对应 index 的元素会被修改成 value； 3. 统计数组里有几个不是 0 的值，如果多于 1 个就输出 flag。 那个 V.unsafeWrite 明显就是要利用了后门。随便试一个越界的 index，触发 segfault，说明程序真的在越界写内存： 上 GDB，触发 segfault，就能定位到写内存的指令： 这里观察一下内存 layout，能知道： %rbx = 0x4200105758 是 Vector 数据结构存放的位置，这个位置头 8 byte 有个不知道干啥的值； %rbx + 8 这里这个 0x320（100）应该是数组长度； %rbx + 0x10 这里开始是数组的元素，并且从寻址方式看，数组元素是连续存储的。 加 watchpoint，看看哪里会读取写入的元素： 0x4095eb 这个 cmp 指令明显就是在比较元素是否为 0 了。 接下来 stepi 一步步跑，找到计数器 +1 的指令，这里可以人工改一下值看看是不是真的能拿到 flag： 到这里程序运行流程基本是搞清楚了，没什么复杂的。 接下来我首先想到的思路是覆盖掉计数器，让它一开始不为0。然而试了试我很快发现这行不通，因为这个计数器是栈上分配的（上面 0x4095ca 指令的操作数 0x48(%rsp)），一来内核 ASLR 会随机化栈的位置没法定位，二来栈空间的初始化后面肯

## Concept

完全不会 Haskell。程序功能看代码猜一下就是了，大概功能是： 1. 程序创建了一个长度 100 的数组（Vector），数组值初始化成 0； 2. 用户输入一个 index 和一个 value，然后 Vector 中对应 index 的元素会被修改成 value； 3. 统计数组里有几个不是 0 的值，如果多于 1 个就输出 flag。 那个 V.unsafeWrite 明显就是要利用了后门。随便试一个越界的 index，触发 segfault，说明程序真的在越界写内存： 上 GDB，触发 segfault，就能定位到写内存的指令： 这里观察一下内存 layout，能知道： %rbx = 0x4200105758 是 Vector 数据结构存放的位置，这个位置头 8 byte 有个不知道干啥的值； %rbx + 8 这里这个 0x320（100）应该是数组长度； %rbx + 0x10 这里开始是数组的元素，并且从寻址方式看，数组元素是连续存储的。 加 watchpoint，看看哪里会读取写入的元素： 0x4095eb 这个 cmp 指令明显就是在比较元素是否为 0 了。 接下来 stepi 一步步跑，找到计数器 +1 的指令，这里可以人工改一下值看看是不是真的能拿到 flag： 到这里程序运行流程基本是搞清楚了，没什么复杂的。 接下来我首先想到的思路是覆盖掉计数器，让它一开始不为0。然而试了试我很快发现这行不通，因为这个计数器是栈上分配的（上面 0x4095ca 指令的操作数 0x48(%rsp)），一来内核 ASLR 会随机化栈的位置没法定位，二来栈空间的初始化后面肯

## Objective

Reproduce the documented solution for 一石二鸟 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 一石二鸟
- 一石二鸟 (command 2)
- 一石二鸟 (command 3)

## Tools

gdb, file

## Phases

### analysis: 一石二鸟

完全不会 Haskell。程序功能看代码猜一下就是了，大概功能是： 1. 程序创建了一个长度 100 的数组（Vector），数组值初始化成 0； 2. 用户输入一个 index 和一个 value，然后 Vector 中对应 index 的元素会被修改成 value； 3. 统计数组里有几个不是 0 的值，如果多于 1 个就输出 flag。 那个 V.unsafeWrite 明显就是要利用了后门。随便试一个越界的 index，触发 segfault，说明程序真的在越界写内存： 上 GDB，触发 segfault，就能定位到写内存的指令： 这里观察一下内存 layout，能知道： %rbx = 0x4200105758 是 Vector 数据结构存放的位置，这个位置头 8 byte 有个不知道干啥的值； %rbx + 8 这里这个 0x320（100）应该是数组长度； %rbx + 0x10 这里开始是数组的元素，并且从寻址方式看，数组元素是连续存储的。 加 watchpoint，看看哪里会读取写入的元素： 0x4095eb 这个 cmp 指令明显就是在比较元素是否为 0 了。 接下来

```bash
./runme 1000000000 1
zsh: segmentation fault (core dumped)  ./runme 1000000000 1
```

### analysis: 一石二鸟 (command 2)

完全不会 Haskell。程序功能看代码猜一下就是了，大概功能是： 1. 程序创建了一个长度 100 的数组（Vector），数组值初始化成 0； 2. 用户输入一个 index 和一个 value，然后 Vector 中对应 index 的元素会被修改成 value； 3. 统计数组里有几个不是 0 的值，如果多于 1 个就输出 flag。 那个 V.unsafeWrite 明显就是要利用了后门。随便试一个越界的 index，触发 segfault，说明程序真的在越界写内存： 上 GDB，触发 segfault，就能定位到写内存的指令： 这里观察一下内存 layout，能知道： %rbx = 0x4200105758 是 Vector 数据结构存放的位置，这个位置头 8 byte 有个不知道干啥的值； %rbx + 8 这里这个 0x320（100）应该是数组长度； %rbx + 0x10 这里开始是数组的元素，并且从寻址方式看，数组元素是连续存储的。 加 watchpoint，看看哪里会读取写入的元素： 0x4095eb 这个 cmp 指令明显就是在比较元素是否为 0 了。 接下来

Documented artifact:
(gdb) run 10000000 1
.......
Program received signal SIGSEGV, Segmentation fault.
0x00000000004094fc in ?? ()
(gdb) display/i $pc
1: x/i $pc
=> 0x4094fc:    mov    %rax,0x10(%rbx,%rcx,8)
(gdb) x/4gx $rbx
0x4200105758:   0x00000000005852b8      0x0000000000000320
0x4200105768:   0x0000000000000000      0x0000000000000000

### analysis: 一石二鸟 (command 3)

完全不会 Haskell。程序功能看代码猜一下就是了，大概功能是： 1. 程序创建了一个长度 100 的数组（Vector），数组值初始化成 0； 2. 用户输入一个 index 和一个 value，然后 Vector 中对应 index 的元素会被修改成 value； 3. 统计数组里有几个不是 0 的值，如果多于 1 个就输出 flag。 那个 V.unsafeWrite 明显就是要利用了后门。随便试一个越界的 index，触发 segfault，说明程序真的在越界写内存： 上 GDB，触发 segfault，就能定位到写内存的指令： 这里观察一下内存 layout，能知道： %rbx = 0x4200105758 是 Vector 数据结构存放的位置，这个位置头 8 byte 有个不知道干啥的值； %rbx + 8 这里这个 0x320（100）应该是数组长度； %rbx + 0x10 这里开始是数组的元素，并且从寻址方式看，数组元素是连续存储的。 加 watchpoint，看看哪里会读取写入的元素： 0x4095eb 这个 cmp 指令明显就是在比较元素是否为 0 了。 接下来

Documented artifact:
(gdb) b *0x4094fc
(gdb) run 10 100
(gdb) rwatch *0x42001057b8
Hardware read watchpoint 2: *0x42001057b8
(gdb) c
Hardware read watchpoint 2: *0x42001057b8
│    0x4095eb        cmpq   $0x0,0x10(%rax,%rcx,8)
│  > 0x4095f1        jne    0x409583

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/cvhc/一石二鸟.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/cvhc/一石二鸟.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
