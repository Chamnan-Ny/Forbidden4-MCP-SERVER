# string

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CF87853D46185A89`
> Repository: susers/Writeups
> Original path: 2017/NUAACTF/pwn/string/Writeup.md
> Source: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2017/NUAACTF/pwn/string/Writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** 2017
**Difficulty:** 

## Description

string Steps 格式化字符串漏洞利用 首先运行string.bin,可以看到运行结果是一个mud game： 大概玩了一下，发现这个游戏似乎只能死亡？每次到最后，龙都会直接把你打爆，然后gg。于是我们用IDA看一下大致逻辑: 其中，atHotel就是故意用来坑人的（？），里面并没有什么有价值的漏洞，然而在findHole这个函数里面我们能看到: 这个printf函数被IDA翻译除了点问题，如果看汇编的话会发现，此处就是printf(&format),这就是一个典型的printf格式化字符串漏洞！然后我们顺着看之后的逻辑，在meetDragon函数里面，有以下内容: 这里会发现，程序用mmap申请了一段可读可写可执行的空间，并且读入我们输入的内容，最后跳转上去执行。这个就是典型的插入shellcode的位置。（其实根据游戏剧情这里也提到了，巫师说【"I will help you! USE YOU SPELL"】，相当于是一种暗示。）shellcode就是一段简单的字节码，这里的shellcode能够完成提权攻击，可以利用pwntools或者上网查找都可以。 为了触发这个跳转，要实现a1[1] = result。这样看起来有点模糊，回溯这个a1的来源，我们能够在main函数看到: 这里的v4是一个堆上的地址，v4相当于是一个数组；然后这个游戏在一开始的时候就把堆的地址输出来了，并且让v4[0]和v4[1]的值分别赋予了两个不同的值。那么也就是说，只要这两个值相等，那么之前在meetDragon函数位置上的a1和result就能够相等，然后触发巫师过来帮忙让你输入shel

## Concept

string Steps 格式化字符串漏洞利用 首先运行string.bin,可以看到运行结果是一个mud game： 大概玩了一下，发现这个游戏似乎只能死亡？每次到最后，龙都会直接把你打爆，然后gg。于是我们用IDA看一下大致逻辑: 其中，atHotel就是故意用来坑人的（？），里面并没有什么有价值的漏洞，然而在findHole这个函数里面我们能看到: 这个printf函数被IDA翻译除了点问题，如果看汇编的话会发现，此处就是printf(&format),这就是一个典型的printf格式化字符串漏洞！然后我们顺着看之后的逻辑，在meetDragon函数里面，有以下内容: 这里会发现，程序用mmap申请了一段可读可写可执行的空间，并且读入我们输入的内容，最后跳转上去执行。这个就是典型的插入shellcode的位置。（其实根据游戏剧情这里也提到了，巫师说【"I will help you! USE YOU SPELL"】，相当于是一种暗示。）shellcode就是一段简单的字节码，这里的shellcode能够完成提权攻击，可以利用pwntools或者上网查找都可以。 为了触发这个跳转，要实现a1[1] = result。这样看起来有点模糊，回溯这个a1的来源，我们能够在main函数看到: 这里的v4是一个堆上的地址，v4相当于是一个数组；然后这个游戏在一开始的时候就把堆的地址输出来了，并且让v4[0]和v4[1]的值分别赋予了两个不同的值。那么也就是说，只要这两个值相等，那么之前在meetDragon函数位置上的a1和result就能够相等，然后触发巫师过来帮忙让你输入shel

## Objective

Reproduce the documented solution for string and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Topic
- Topic** (command 2)
- Topic** (command 3)

## Tools

python, pwntools, gdb

## Phases

### analysis: **Topic**

string Steps 格式化字符串漏洞利用 首先运行string.bin,可以看到运行结果是一个mud game： 大概玩了一下，发现这个游戏似乎只能死亡？每次到最后，龙都会直接把你打爆，然后gg。于是我们用IDA看一下大致逻辑: 其中，atHotel就是故意用来坑人的（？），里面并没有什么有价值的漏洞，然而在findHole这个函数里面我们能看到: 这个printf函数被IDA翻译除了点问题，如果看汇编的话会发现，此处就是printf(&format),这就是一个典型的printf格式化字符串漏洞！然后我们顺着看之后的逻辑，在meetDragon函数里面，有以下内容: 这里会发现，程序用mmap申请了一段可读可写可执行的空间，并且读入我们输入的内容，最后跳转上去执行。这个就是典型的插入shellcode的位置。（其实根据游戏剧情这里也提到了，巫师说【"I will help you! USE YOU SPELL"】，相当于是一种暗示。）shellcode就是一段简单的字节码，这里的shellcode能够完成提权攻击，可以利用pwntools或者上网查找都可以。 为了触发这个跳转，

```c
if ( strlen(&s) <= 0xC )
  {
    puts("Creating a new player.");
    atHotel();
    findHole();
    meetDragon((_DWORD *)a1);
  }
  else
  {
    puts("Hei! What's up!");
  }
```

**Expected:** printf("%d",a);
...
char input[20];
scanf("%s",input); // 此时输入%x,%x
printf(input,a);
...
printf("%2$d %2$#x; %1$d %1$#x",16,17)
// 输出为  17 0x11; 16 0x10
...
0000000...00000000%7$n
|---  85 个 0 ---|
...
%08x
...
0x55*'a' + "%7$hhn"

### analysis: **Topic** (command 2)

string Steps 格式化字符串漏洞利用 首先运行string.bin,可以看到运行结果是一个mud game： 大概玩了一下，发现这个游戏似乎只能死亡？每次到最后，龙都会直接把你打爆，然后gg。于是我们用IDA看一下大致逻辑: 其中，atHotel就是故意用来坑人的（？），里面并没有什么有价值的漏洞，然而在findHole这个函数里面我们能看到: 这个printf函数被IDA翻译除了点问题，如果看汇编的话会发现，此处就是printf(&format),这就是一个典型的printf格式化字符串漏洞！然后我们顺着看之后的逻辑，在meetDragon函数里面，有以下内容: 这里会发现，程序用mmap申请了一段可读可写可执行的空间，并且读入我们输入的内容，最后跳转上去执行。这个就是典型的插入shellcode的位置。（其实根据游戏剧情这里也提到了，巫师说【"I will help you! USE YOU SPELL"】，相当于是一种暗示。）shellcode就是一段简单的字节码，这里的shellcode能够完成提权攻击，可以利用pwntools或者上网查找都可以。 为了触发这个跳转，

```c
if ( v1 == 1 )
  {
    puts("A voice heard in your mind");
    puts("'Give me an address'");
    __isoc99_scanf("%ld", &v2);
    puts("And, you wish is:");
    __isoc99_scanf("%s", &format);
    puts("Your wish is");
    printf(&format, &format);
    puts("I hear it, I hear it....");
  }
```

**Expected:** printf("%d",a);
...
char input[20];
scanf("%s",input); // 此时输入%x,%x
printf(input,a);
...
printf("%2$d %2$#x; %1$d %1$#x",16,17)
// 输出为  17 0x11; 16 0x10
...
0000000...00000000%7$n
|---  85 个 0 ---|
...
%08x
...
0x55*'a' + "%7$hhn"

### analysis: **Topic** (command 3)

string Steps 格式化字符串漏洞利用 首先运行string.bin,可以看到运行结果是一个mud game： 大概玩了一下，发现这个游戏似乎只能死亡？每次到最后，龙都会直接把你打爆，然后gg。于是我们用IDA看一下大致逻辑: 其中，atHotel就是故意用来坑人的（？），里面并没有什么有价值的漏洞，然而在findHole这个函数里面我们能看到: 这个printf函数被IDA翻译除了点问题，如果看汇编的话会发现，此处就是printf(&format),这就是一个典型的printf格式化字符串漏洞！然后我们顺着看之后的逻辑，在meetDragon函数里面，有以下内容: 这里会发现，程序用mmap申请了一段可读可写可执行的空间，并且读入我们输入的内容，最后跳转上去执行。这个就是典型的插入shellcode的位置。（其实根据游戏剧情这里也提到了，巫师说【"I will help you! USE YOU SPELL"】，相当于是一种暗示。）shellcode就是一段简单的字节码，这里的shellcode能够完成提权攻击，可以利用pwntools或者上网查找都可以。 为了触发这个跳转，

```c
result = (unsigned int)a1[1];
  if ( *a1 == (_DWORD)result )
  {
    puts("Wizard: I will help you! USE YOU SPELL");
    v2 = (__int64 (__fastcall *)(_QWORD, void *))mmap(0LL, 0x1000uLL, 7, 33, -1, 0LL);
    buf = v2;
    v4 = v2;
    read(0, v2, 0x100uLL);
    result = buf(0LL, v4);
  }
```

**Expected:** printf("%d",a);
...
char input[20];
scanf("%s",input); // 此时输入%x,%x
printf(input,a);
...
printf("%2$d %2$#x; %1$d %1$#x",16,17)
// 输出为  17 0x11; 16 0x10
...
0000000...00000000%7$n
|---  85 个 0 ---|
...
%08x
...
0x55*'a' + "%7$hhn"

## Source

- Repository: `susers/Writeups`
- Path: `2017/NUAACTF/pwn/string/Writeup.md`
- Commit: `2b7977525e55889777895ac24b38ec87ca923d70`
- URL: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2017/NUAACTF/pwn/string/Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
