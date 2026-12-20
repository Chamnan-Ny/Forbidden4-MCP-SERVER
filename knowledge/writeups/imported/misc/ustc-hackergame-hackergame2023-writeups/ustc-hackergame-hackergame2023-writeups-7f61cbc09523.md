# gaawomonggong

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE233F388BCDE369`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/gaawomonggong/writeup.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/gaawomonggong/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

方法的前半部分寻找修改库函数地址的方法是一样的，可以参考官方或他人题解。开始~~嘉禾望岗~~分道扬镳的地方是修改的地址及此后的利用手段。这里提供一种使用 one-gadget 的做法。我最开始尝试 one-gadget 的原因只是为了偷懒（把什么函数的 GOT 改成 system ，然后让它的第一个参数，也就是 RDI 寄存器指向 /bin/sh\0 或 cat /flag 实在有点难，特别是这个不知道栈地址的程序）。但 one-gadget 存在约束，只有当寄存器或栈符合特定条件时才能执行 shell。 在源码中看到了 GET 和 PUT 函数可能可以通过无符号 32 位整数取到负的索引（印证了题面的信息）。看一下存储数字的缓存的地方，是 .bss 节，前面（更低地址处）是 .got.plt 表，在运行的时候存放着程序中使用的库函数的真实地址，而且还是可写的。但 libc 库是未知的，我们要先泄漏地址，然后通过两个函数的地址差来泄漏 libc 的版本。 从 isatty 和 fread 入手，isatty 的 GOT 地址为 0x6020，fread 的是 0x6028。缓存的地址为 0x6100（由于 PIE，上述三个地址都不是真实的虚拟地址，但偏移是固定的），两个函数的 GOT 对应的索引为 -56、-55 和 -54、-53（注意这是 64 位应用程序，而缓存是 32 位整数数组），改成无符号整数就是 4294967240、4294967241 和 4294967242、4294967243。于是下面的输入用于泄漏 libc 的版本（C 语言转义字符串形式，及对应的 B

## Concept

方法的前半部分寻找修改库函数地址的方法是一样的，可以参考官方或他人题解。开始~~嘉禾望岗~~分道扬镳的地方是修改的地址及此后的利用手段。这里提供一种使用 one-gadget 的做法。我最开始尝试 one-gadget 的原因只是为了偷懒（把什么函数的 GOT 改成 system ，然后让它的第一个参数，也就是 RDI 寄存器指向 /bin/sh\0 或 cat /flag 实在有点难，特别是这个不知道栈地址的程序）。但 one-gadget 存在约束，只有当寄存器或栈符合特定条件时才能执行 shell。 在源码中看到了 GET 和 PUT 函数可能可以通过无符号 32 位整数取到负的索引（印证了题面的信息）。看一下存储数字的缓存的地方，是 .bss 节，前面（更低地址处）是 .got.plt 表，在运行的时候存放着程序中使用的库函数的真实地址，而且还是可写的。但 libc 库是未知的，我们要先泄漏地址，然后通过两个函数的地址差来泄漏 libc 的版本。 从 isatty 和 fread 入手，isatty 的 GOT 地址为 0x6020，fread 的是 0x6028。缓存的地址为 0x6100（由于 PIE，上述三个地址都不是真实的虚拟地址，但偏移是固定的），两个函数的 GOT 对应的索引为 -56、-55 和 -54、-53（注意这是 64 位应用程序，而缓存是 32 位整数数组），改成无符号整数就是 4294967240、4294967241 和 4294967242、4294967243。于是下面的输入用于泄漏 libc 的版本（C 语言转义字符串形式，及对应的 B

## Objective

Reproduce the documented solution for gaawomonggong and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- It's MyCalculator!!!!! 非预期解
- It's MyCalculator!!!!! 非预期解 (command 2)
- It's MyCalculator!!!!! 非预期解 (command 3)

## Tools

file

## Phases

### analysis: It's MyCalculator!!!!! 非预期解

方法的前半部分寻找修改库函数地址的方法是一样的，可以参考官方或他人题解。开始~~嘉禾望岗~~分道扬镳的地方是修改的地址及此后的利用手段。这里提供一种使用 one-gadget 的做法。我最开始尝试 one-gadget 的原因只是为了偷懒（把什么函数的 GOT 改成 system ，然后让它的第一个参数，也就是 RDI 寄存器指向 /bin/sh\0 或 cat /flag 实在有点难，特别是这个不知道栈地址的程序）。但 one-gadget 存在约束，只有当寄存器或栈符合特定条件时才能执行 shell。 在源码中看到了 GET 和 PUT 函数可能可以通过无符号 32 位整数取到负的索引（印证了题面的信息）。看一下存储数字的缓存的地方，是 .bss 节，前面（更低地址处）是 .got.plt 表，在运行的时候存放着程序中使用的库函数的真实地址，而且还是可写的。但 libc 库是未知的，我们要先泄漏地址，然后通过两个函数的地址差来泄漏 libc 的版本。 从 isatty 和 fread 入手，isatty 的 GOT 地址为 0x6020，fread 的是 0x6028。缓存的地址为

Documented artifact:
output = -1999255648 (Stored as idx 0)
output = 32725 (Stored as idx 1)
output = -1999792720 (Stored as idx 2)
output = 32725 (Stored as idx 3)

**Expected:** GET 4294967240\nGET 4294967241\nGET 4294967242\nGET 4294967243\n
...
R0VUIDQyOTQ5NjcyNDAKR0VUIDQyOTQ5NjcyNDEKR0VUIDQyOTQ5NjcyNDIKR0VUIDQyOTQ5NjcyNDMK
EOF
...
PUT 4294967242 0-149505+GET 4294967240\n
...
UFVUIDQyOTQ5NjcyNDIgMC0xNDk1MDUrR0VUIDQyOTQ5NjcyNDAK
EOF

### analysis: It's MyCalculator!!!!! 非预期解 (command 2)

方法的前半部分寻找修改库函数地址的方法是一样的，可以参考官方或他人题解。开始~~嘉禾望岗~~分道扬镳的地方是修改的地址及此后的利用手段。这里提供一种使用 one-gadget 的做法。我最开始尝试 one-gadget 的原因只是为了偷懒（把什么函数的 GOT 改成 system ，然后让它的第一个参数，也就是 RDI 寄存器指向 /bin/sh\0 或 cat /flag 实在有点难，特别是这个不知道栈地址的程序）。但 one-gadget 存在约束，只有当寄存器或栈符合特定条件时才能执行 shell。 在源码中看到了 GET 和 PUT 函数可能可以通过无符号 32 位整数取到负的索引（印证了题面的信息）。看一下存储数字的缓存的地方，是 .bss 节，前面（更低地址处）是 .got.plt 表，在运行的时候存放着程序中使用的库函数的真实地址，而且还是可写的。但 libc 库是未知的，我们要先泄漏地址，然后通过两个函数的地址差来泄漏 libc 的版本。 从 isatty 和 fread 入手，isatty 的 GOT 地址为 0x6020，fread 的是 0x6028。缓存的地址为

```bash
/bin/sh: 0: cannot open PUT 4294967242 0-149505+GET 4294967240
: No such file
```

**Expected:** GET 4294967240\nGET 4294967241\nGET 4294967242\nGET 4294967243\n
...
R0VUIDQyOTQ5NjcyNDAKR0VUIDQyOTQ5NjcyNDEKR0VUIDQyOTQ5NjcyNDIKR0VUIDQyOTQ5NjcyNDMK
EOF
...
PUT 4294967242 0-149505+GET 4294967240\n
...
UFVUIDQyOTQ5NjcyNDIgMC0xNDk1MDUrR0VUIDQyOTQ5NjcyNDAK
EOF

### analysis: It's MyCalculator!!!!! 非预期解 (command 3)

方法的前半部分寻找修改库函数地址的方法是一样的，可以参考官方或他人题解。开始~~嘉禾望岗~~分道扬镳的地方是修改的地址及此后的利用手段。这里提供一种使用 one-gadget 的做法。我最开始尝试 one-gadget 的原因只是为了偷懒（把什么函数的 GOT 改成 system ，然后让它的第一个参数，也就是 RDI 寄存器指向 /bin/sh\0 或 cat /flag 实在有点难，特别是这个不知道栈地址的程序）。但 one-gadget 存在约束，只有当寄存器或栈符合特定条件时才能执行 shell。 在源码中看到了 GET 和 PUT 函数可能可以通过无符号 32 位整数取到负的索引（印证了题面的信息）。看一下存储数字的缓存的地方，是 .bss 节，前面（更低地址处）是 .got.plt 表，在运行的时候存放着程序中使用的库函数的真实地址，而且还是可写的。但 libc 库是未知的，我们要先泄漏地址，然后通过两个函数的地址差来泄漏 libc 的版本。 从 isatty 和 fread 入手，isatty 的 GOT 地址为 0x6020，fread 的是 0x6028。缓存的地址为

```bash
/flag\0\nPUT 4294967242 0-149505+GET 4294967240\n
```

**Expected:** GET 4294967240\nGET 4294967241\nGET 4294967242\nGET 4294967243\n
...
R0VUIDQyOTQ5NjcyNDAKR0VUIDQyOTQ5NjcyNDEKR0VUIDQyOTQ5NjcyNDIKR0VUIDQyOTQ5NjcyNDMK
EOF
...
PUT 4294967242 0-149505+GET 4294967240\n
...
UFVUIDQyOTQ5NjcyNDIgMC0xNDk1MDUrR0VUIDQyOTQ5NjcyNDAK
EOF

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/gaawomonggong/writeup.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/gaawomonggong/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
