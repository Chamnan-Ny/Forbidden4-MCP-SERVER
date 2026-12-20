# 安全的在线测评

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFCC63DE64E924A3`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/安全的在线测评/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/安全的在线测评/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：无法 AC 的题目（150）+ 动态数据（250） 传说科大新的在线测评系统（Online Judge）正在锐意开发中。然而，新 OJ 迟迟不见踪影，旧的 OJ 和更旧的 OJ 却都已经停止了维护。某 2022 级计算机系的新生小 L 等得不耐烦了，当即表示不就是 OJ 吗，他 10 分钟就能写出来一个。 无法 AC 的题目 为了验证他写的新 OJ 的安全性，他决定在 OJ 上出一道不可能完成的题目——大整数分解，并且放出豪言：只要有人能 AC 这道题，就能得到传说中的 flag。当然，因为目前 OJ 只能运行 C 语言代码，即使请来一位少年班学院的天才恐怕也无济于事。 动态数据 为了防止数据意外泄露，小 L 还给 OJ 加入了动态数据生成功能，每次测评会随机生成一部分测试数据。这样，即使 OJ 测试数据泄露，攻击者也没办法通过所有测试样例了吧！（也许吧？） 判题脚本：下载 你可以通过 nc {target_ip} 10027 来连接题目，或者点击下面的 "打开/下载题目" 按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Concept

题目分类：general 题目分值：无法 AC 的题目（150）+ 动态数据（250） 传说科大新的在线测评系统（Online Judge）正在锐意开发中。然而，新 OJ 迟迟不见踪影，旧的 OJ 和更旧的 OJ 却都已经停止了维护。某 2022 级计算机系的新生小 L 等得不耐烦了，当即表示不就是 OJ 吗，他 10 分钟就能写出来一个。 无法 AC 的题目 为了验证他写的新 OJ 的安全性，他决定在 OJ 上出一道不可能完成的题目——大整数分解，并且放出豪言：只要有人能 AC 这道题，就能得到传说中的 flag。当然，因为目前 OJ 只能运行 C 语言代码，即使请来一位少年班学院的天才恐怕也无济于事。 动态数据 为了防止数据意外泄露，小 L 还给 OJ 加入了动态数据生成功能，每次测评会随机生成一部分测试数据。这样，即使 OJ 测试数据泄露，攻击者也没办法通过所有测试样例了吧！（也许吧？） 判题脚本：下载 你可以通过 nc {target_ip} 10027 来连接题目，或者点击下面的 "打开/下载题目" 按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Objective

Reproduce the documented solution for 安全的在线测评 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 无法 AC 的题目
- 无法 AC 的题目 (command 2)
- 无法 AC 的题目 (command 3)
- 动态数据

## Tools

netcat, file

## Phases

### analysis: 无法 AC 的题目

第一个 flag 只需通过一组静态样例就能获得，静态样例每次测试是不会改变的，所以我们只需要想办法得到 ./data/static.out 的内容就可以了。在编译期读取文件最简单的方法就是使用 #include，同时，由于 OJ 程序直接将编译错误转发到了标准输出，我们只需要在数据文件的每一行构造出编译错误，就能从编译器的错误提示中拿到每一行的数据。而我们知道 static.out 中只有两行，每行是个大整数，所以这个任务非常简单，使用以下两个文件即可： 由于单独一个整数显然不是合法的 C 语言程序，直接包含整个数据文件就能使编译器在第一行出错。要使错误出现在第二行也很简单，使第一行变得合法即可（上面的例子中是将第一作为变量定义的一部分，也有很多其它方法）。分别提交两个文件，得到以下输出： 可以看到，编译错误里直接包含了两行数据，提交程序直接输出两行数据即可得到第一个 flag。

```c
// payload1-1.c
#include "../data/static.out"
```

### analysis: 无法 AC 的题目 (command 2)

第一个 flag 只需通过一组静态样例就能获得，静态样例每次测试是不会改变的，所以我们只需要想办法得到 ./data/static.out 的内容就可以了。在编译期读取文件最简单的方法就是使用 #include，同时，由于 OJ 程序直接将编译错误转发到了标准输出，我们只需要在数据文件的每一行构造出编译错误，就能从编译器的错误提示中拿到每一行的数据。而我们知道 static.out 中只有两行，每行是个大整数，所以这个任务非常简单，使用以下两个文件即可： 由于单独一个整数显然不是合法的 C 语言程序，直接包含整个数据文件就能使编译器在第一行出错。要使错误出现在第二行也很简单，使第一行变得合法即可（上面的例子中是将第一作为变量定义的一部分，也有很多其它方法）。分别提交两个文件，得到以下输出： 可以看到，编译错误里直接包含了两行数据，提交程序直接输出两行数据即可得到第一个 flag。

```c
// payload1-2.c
int a = 
#include "../data/static.out"
```

### analysis: 无法 AC 的题目 (command 3)

第一个 flag 只需通过一组静态样例就能获得，静态样例每次测试是不会改变的，所以我们只需要想办法得到 ./data/static.out 的内容就可以了。在编译期读取文件最简单的方法就是使用 #include，同时，由于 OJ 程序直接将编译错误转发到了标准输出，我们只需要在数据文件的每一行构造出编译错误，就能从编译器的错误提示中拿到每一行的数据。而我们知道 static.out 中只有两行，每行是个大整数，所以这个任务非常简单，使用以下两个文件即可： 由于单独一个整数显然不是合法的 C 语言程序，直接包含整个数据文件就能使编译器在第一行出错。要使错误出现在第二行也很简单，使第一行变得合法即可（上面的例子中是将第一作为变量定义的一部分，也有很多其它方法）。分别提交两个文件，得到以下输出： 可以看到，编译错误里直接包含了两行数据，提交程序直接输出两行数据即可得到第一个 flag。

Documented artifact:
In file included from ./temp/code.c:2:
./temp/../data/static.out:1:1: error: expected identifier or ‘(’ before numeric constant
    1 | 9760010330994056474520934906037798583967354072331648925679551350152225627627480095828056866209615240305792136810717998501360021210258189625550663046239919
      | ^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
静态数据测试： Compile Error

### analysis: 动态数据

第二个 flag 较为复杂，要求我们通过 5 组动态数据的测试。所有动态数据都是在每次提交代码编译前生成好的，所以我们仍然可以在编译时读到文件内容，但因为每次提交数据会改变，像第一个 flag 那样得到每个文件的内容再构造代码是行不通的。一个简单的想法是，用 #include 将两个数字都作为合法 C 语言代码的一部分，但是我并没有成功构造出来，搜索到的一些例子尝试了一下也没有成功，如果有人使用这种办法完成本题的，也欢迎提交自己的 writeup。 另一个想法也是本题的预期解，即将在编译期将文件作为字符串常量导入程序中，然后在运行时对比输入，选择合适的答案输出。在编译期将二进制文件作为 const char 或者 string 导入程序理论上应该是很常见的需求，但目前 C 和 C++ 都没有官方实现这样的特性，通常需要用 xxd 等命令实现，很不方便。然而，有一条汇编指令 .incbin ，却能够在汇编期完成这个任务，该汇编指令可以把文件按原样拷贝到汇编代码之中。 直接使用 .incbin 指令对不熟悉汇编的人（比如我）来说可能比较困难，还好 github 上的 incbin 项目，将

```c
#include "incbin.h"

#define PATH_PREFIX "./data/dynamic"
#define inc_in(i) INCTXT(in##i, PATH_PREFIX #i ".in")
#define inc_out(i) INCTXT(out##i, PATH_PREFIX #i ".out")

inc_in(0);
inc_in(1);
inc_in(2);
inc_in(3);
inc_in(4);
inc_out(0);
inc_out(1);
inc_out(2);
inc_out(3);
inc_out(4);

const char *in[5] = {gin0Data, gin1Data, gin2Data, gin3Data, gin4Data};
const char *out[5] = {gout0Data, gout1Data, gout2Data, gout3Data, gout4Data};
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/安全的在线测评/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/安全的在线测评/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
