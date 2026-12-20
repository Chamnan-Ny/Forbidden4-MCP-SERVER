# 不宽的宽字符

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9EB9C85207100D8E`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/不宽的宽字符/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/不宽的宽字符/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：150 A 同学决定让他设计的 Windows 程序更加「国际化」一些，首先要做的就是读写各种语言写下的文件名。于是他放弃 C 语言中的 char，转而使用宽字符 wchar_t，显然这是一个国际化的好主意。 经过一番思考，他写出了下面这样的代码，用来读入文件名： 转换后要怎么打开文件呢？小 A 使用了 C++ 最常见的写法： 可惜的是，某些版本的 C++ 编译器以及其自带的头文件中，文件名是 char 类型的，因此这并不正确。这时候小 A 灵光一闪，欸🤓👆，我为什么不做一个转换呢？于是： 随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。然而，代价是什么呢？ 现在你拿到了小 A 程序的一部分，小 A 通过在文件名后面加上一些内容，让你不能读取藏有 flag 的文件。 你需要的就是使用某种输入，读取到文件 theflag 的内容（完整位置是：Z:\theflag）。 注：为了使得它能在一些系统上正确地运行，我们使用 Docker 作了一些封装，并且使用 WinAPI 来保证行为一致，不过这并不是题目的重点。 完整题目附件下载 题目核心逻辑预览（点击展开） 你可以通过 nc {target_ip} 14202 来连接题目，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

## Concept

题目分类：general 题目分值：150 A 同学决定让他设计的 Windows 程序更加「国际化」一些，首先要做的就是读写各种语言写下的文件名。于是他放弃 C 语言中的 char，转而使用宽字符 wchar_t，显然这是一个国际化的好主意。 经过一番思考，他写出了下面这样的代码，用来读入文件名： 转换后要怎么打开文件呢？小 A 使用了 C++ 最常见的写法： 可惜的是，某些版本的 C++ 编译器以及其自带的头文件中，文件名是 char 类型的，因此这并不正确。这时候小 A 灵光一闪，欸🤓👆，我为什么不做一个转换呢？于是： 随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。然而，代价是什么呢？ 现在你拿到了小 A 程序的一部分，小 A 通过在文件名后面加上一些内容，让你不能读取藏有 flag 的文件。 你需要的就是使用某种输入，读取到文件 theflag 的内容（完整位置是：Z:\theflag）。 注：为了使得它能在一些系统上正确地运行，我们使用 Docker 作了一些封装，并且使用 WinAPI 来保证行为一致，不过这并不是题目的重点。 完整题目附件下载 题目核心逻辑预览（点击展开） 你可以通过 nc {target_ip} 14202 来连接题目，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

## Objective

Reproduce the documented solution for 不宽的宽字符 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目描述
- 题目描述 (command 2)
- 题目描述 (command 3)
- 解法

## Tools

netcat, python, file, docker

## Phases

### analysis: 题目描述

题目分类：general 题目分值：150 A 同学决定让他设计的 Windows 程序更加「国际化」一些，首先要做的就是读写各种语言写下的文件名。于是他放弃 C 语言中的 char，转而使用宽字符 wchar_t，显然这是一个国际化的好主意。 经过一番思考，他写出了下面这样的代码，用来读入文件名： 转换后要怎么打开文件呢？小 A 使用了 C++ 最常见的写法： 可惜的是，某些版本的 C++ 编译器以及其自带的头文件中，文件名是 char 类型的，因此这并不正确。这时候小 A 灵光一闪，欸🤓👆，我为什么不做一个转换呢？于是： 随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。然而，代价是什么呢？ 现在你拿到了小 A 程序的一部分，小 A 通过在文件名后面加上一些内容，让你不能读取藏有 flag 的文件。 你需要的就是使用某种输入，读取到文件 theflag 的内容（完整位置是：Z:\theflag）。 注：为了使得它能在一些系统上正确地运行，我们使用 Docker 作了一些封装，并且使用 WinAPI 来保证行为一致，不过这并不是题目的重点。

```cpp
// Read the filename
std::wstring filename;
std::getline(std::wcin, filename);
```

### analysis: 题目描述 (command 2)

题目分类：general 题目分值：150 A 同学决定让他设计的 Windows 程序更加「国际化」一些，首先要做的就是读写各种语言写下的文件名。于是他放弃 C 语言中的 char，转而使用宽字符 wchar_t，显然这是一个国际化的好主意。 经过一番思考，他写出了下面这样的代码，用来读入文件名： 转换后要怎么打开文件呢？小 A 使用了 C++ 最常见的写法： 可惜的是，某些版本的 C++ 编译器以及其自带的头文件中，文件名是 char 类型的，因此这并不正确。这时候小 A 灵光一闪，欸🤓👆，我为什么不做一个转换呢？于是： 随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。然而，代价是什么呢？ 现在你拿到了小 A 程序的一部分，小 A 通过在文件名后面加上一些内容，让你不能读取藏有 flag 的文件。 你需要的就是使用某种输入，读取到文件 theflag 的内容（完整位置是：Z:\theflag）。 注：为了使得它能在一些系统上正确地运行，我们使用 Docker 作了一些封装，并且使用 WinAPI 来保证行为一致，不过这并不是题目的重点。

```cpp
// Create the file object and open the file specified
std::wifstream f(filename);
```

### analysis: 题目描述 (command 3)

题目分类：general 题目分值：150 A 同学决定让他设计的 Windows 程序更加「国际化」一些，首先要做的就是读写各种语言写下的文件名。于是他放弃 C 语言中的 char，转而使用宽字符 wchar_t，显然这是一个国际化的好主意。 经过一番思考，他写出了下面这样的代码，用来读入文件名： 转换后要怎么打开文件呢？小 A 使用了 C++ 最常见的写法： 可惜的是，某些版本的 C++ 编译器以及其自带的头文件中，文件名是 char 类型的，因此这并不正确。这时候小 A 灵光一闪，欸🤓👆，我为什么不做一个转换呢？于是： 随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。然而，代价是什么呢？ 现在你拿到了小 A 程序的一部分，小 A 通过在文件名后面加上一些内容，让你不能读取藏有 flag 的文件。 你需要的就是使用某种输入，读取到文件 theflag 的内容（完整位置是：Z:\theflag）。 注：为了使得它能在一些系统上正确地运行，我们使用 Docker 作了一些封装，并且使用 WinAPI 来保证行为一致，不过这并不是题目的重点。

```cpp
std::wifstream f((char*)filename);
```

### analysis: 解法

我们首先来讨论题目的构造。本题目要求读取一个路径为 Z:\theflag 的文件。通过下载附件并构建 Docker 容器，您应该可以发现 wider.exe 程序运行时的当前目录 (Current directory) 就是 Z:\。此时为了读取这个文件，使用 Z:\theflag 或者 theflag 传入 open() 都是可以的。不幸的是，题目在转换完选手的输入后，在字符串的后面加上了一段文字，使其不可能完全等于被读取的文件名。然而，真的是这样吗？我们刚才是从二进制数据的角度去理解这个过程的，现在换成用字符串的角度去理解。已经知道，字符串是 NULL 结尾 (zero-terminated) 的，如果在字符串的中间加入一个 \0，就可以在字符串层面丢弃后面的内容。尽管我们不能从终端输入 \0，代码中的宽字符到窄字符的转换为我们提供了帮助。如果我们构造十六进制 uvwx 这样的字符，在将其从宽字符转换为窄字符的过程中，内存布局会是下面这样（注意，系统平台是小端字节序的 (little-endian)）： 按照刚才的想法，我们想要的结果是一个 g\0 这样子的字符作为结束，以此来抛弃

Documented artifact:
7      4 3      0 7      4 3      0
         +--------+--------+--------+--------+
wchar_t  |    w        x        u        v   |
         +--------+--------+--------+--------+
char     |    w        x   |    u        v   |
         +--------+--------+--------+--------+

### analysis: 解法 (command 2)

我们首先来讨论题目的构造。本题目要求读取一个路径为 Z:\theflag 的文件。通过下载附件并构建 Docker 容器，您应该可以发现 wider.exe 程序运行时的当前目录 (Current directory) 就是 Z:\。此时为了读取这个文件，使用 Z:\theflag 或者 theflag 传入 open() 都是可以的。不幸的是，题目在转换完选手的输入后，在字符串的后面加上了一段文字，使其不可能完全等于被读取的文件名。然而，真的是这样吗？我们刚才是从二进制数据的角度去理解这个过程的，现在换成用字符串的角度去理解。已经知道，字符串是 NULL 结尾 (zero-terminated) 的，如果在字符串的中间加入一个 \0，就可以在字符串层面丢弃后面的内容。尽管我们不能从终端输入 \0，代码中的宽字符到窄字符的转换为我们提供了帮助。如果我们构造十六进制 uvwx 这样的字符，在将其从宽字符转换为窄字符的过程中，内存布局会是下面这样（注意，系统平台是小端字节序的 (little-endian)）： 按照刚才的想法，我们想要的结果是一个 g\0 这样子的字符作为结束，以此来抛弃

Documented artifact:
+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+
wchar_t  |                桴                 |                晥                 |                慬                 |                g                  |
         +--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+
hex      |       7 4       |       6 8       |       6 6       |       6 5       |       6 1       |       6 c       |       6 7       |       0 0       |
         +--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+--------+
char     |        t        |        h        |        e        |        f        |        l        |        a        |        g        |        \0       |
         +--------+--------+--------+--------+--------+----

### analysis: 附注

@taoky: 之所以要弄成 Windows 程序，是因为 POSIX 的 wchar_t 是 32 位的。 这道题最初始的版本是直接用 C++ std 的，但是在 wine + Linux terminal 下跑输入会变成 UTF-8，所以改成了用 Windows API 读数据。熟悉 Windows API 的同学可能会疑惑为什么不使用 ReadConsoleW()。这是因为：部署的时候题目程序实际的 I/O 是 socket 而不是 console，如果用 ReadConsoleW 的话，在 wine 下跑会抛出句柄无效的错误。 有人说这个逻辑明显是错误的，可能是因为小 A 拿了个纯中文名测试没问题吧（ 另外题目里面的 inputBuffer，如果里面都没有 0，似乎可能造成 MultiByteToWideChar 之后 buf 也不以 0 结尾的问题。 最后，作为 Linux 用户，我只有一句话：All in UTF-8 不香吗？反正 UTF-16 也没法准确地 O(1) 获取第 n 个字符嘛。 @zzh1996 补充： 在 Python 中执行 b'theflag\x00'.

```c
#include 
#include 
#include 

int main() {
    setlocale(LC_ALL, "");

    wchar_t buffer[256];
    fgetws(buffer, 256, stdin);

    for (int i = 0; buffer[i] != L'\0'; i++) {
        wchar_t wc = buffer[i];
        unsigned char *bytes = (unsigned char*) &wc;
        int size = sizeof(wchar_t);

        wprintf(L"Character %c in hexadecimal: ", wc);
        for (int j = 0; j < size; j++) {
            wprintf(L"%02x ", bytes[j]);
        }
        wprintf(L"\n");
    }

    return 0;
}
```

### analysis: 附注 (command 2)

@taoky: 之所以要弄成 Windows 程序，是因为 POSIX 的 wchar_t 是 32 位的。 这道题最初始的版本是直接用 C++ std 的，但是在 wine + Linux terminal 下跑输入会变成 UTF-8，所以改成了用 Windows API 读数据。熟悉 Windows API 的同学可能会疑惑为什么不使用 ReadConsoleW()。这是因为：部署的时候题目程序实际的 I/O 是 socket 而不是 console，如果用 ReadConsoleW 的话，在 wine 下跑会抛出句柄无效的错误。 有人说这个逻辑明显是错误的，可能是因为小 A 拿了个纯中文名测试没问题吧（ 另外题目里面的 inputBuffer，如果里面都没有 0，似乎可能造成 MultiByteToWideChar 之后 buf 也不以 0 结尾的问题。 最后，作为 Linux 用户，我只有一句话：All in UTF-8 不香吗？反正 UTF-16 也没法准确地 O(1) 获取第 n 个字符嘛。 @zzh1996 补充： 在 Python 中执行 b'theflag\x00'.

```bash
测试abc
Character 测 in hexadecimal: 4b 6d
Character 试 in hexadecimal: d5 8b
Character a in hexadecimal: 61 00
Character b in hexadecimal: 62 00
Character c in hexadecimal: 63 00
Character
 in hexadecimal: 0a 00
```

### analysis: 附注 (command 3)

@taoky: 之所以要弄成 Windows 程序，是因为 POSIX 的 wchar_t 是 32 位的。 这道题最初始的版本是直接用 C++ std 的，但是在 wine + Linux terminal 下跑输入会变成 UTF-8，所以改成了用 Windows API 读数据。熟悉 Windows API 的同学可能会疑惑为什么不使用 ReadConsoleW()。这是因为：部署的时候题目程序实际的 I/O 是 socket 而不是 console，如果用 ReadConsoleW 的话，在 wine 下跑会抛出句柄无效的错误。 有人说这个逻辑明显是错误的，可能是因为小 A 拿了个纯中文名测试没问题吧（ 另外题目里面的 inputBuffer，如果里面都没有 0，似乎可能造成 MultiByteToWideChar 之后 buf 也不以 0 结尾的问题。 最后，作为 Linux 用户，我只有一句话：All in UTF-8 不香吗？反正 UTF-16 也没法准确地 O(1) 获取第 n 个字符嘛。 @zzh1996 补充： 在 Python 中执行 b'theflag\x00'.

```bash
测试abc
Character 娴 in hexadecimal: 34 5a
Character 嬭 in hexadecimal: 2d 5b
Character 瘯 in hexadecimal: 2f 76
Character a in hexadecimal: 61 00
Character b in hexadecimal: 62 00
Character c in hexadecimal: 63 00
Character
 in hexadecimal: 0a 00
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/不宽的宽字符/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/不宽的宽字符/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
