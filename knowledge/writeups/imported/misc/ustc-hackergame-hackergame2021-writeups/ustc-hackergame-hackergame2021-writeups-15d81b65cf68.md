# Amnesia

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-97D391B49265FC03`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/Amnesia/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/Amnesia/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：轻度失忆（150）+ 记忆清除（200） 你的程序只需要输出字符串 Hello, world!（结尾有无换行均可）并正常结束。 编译指令：gcc -O file.c -m32 运行指令：./a.out 编译器版本：Docker 镜像 ustclug/debian:10 中 apt update && apt -y upgrade && apt install -y gcc=4:8.3.0-1 gcc-multilib=4:8.3.0-1 的版本 轻度失忆 编译后 ELF 文件的 .data 和 .rodata 段会被清零。 连接题目：nc {target_ip} 10051 或网页终端 判题脚本：下载 记忆清除 编译后 ELF 文件的 .text 段会被清零。 连接题目：nc {target_ip} 10061 或网页终端 判题脚本：下载 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Concept

题目分类：binary 题目分值：轻度失忆（150）+ 记忆清除（200） 你的程序只需要输出字符串 Hello, world!（结尾有无换行均可）并正常结束。 编译指令：gcc -O file.c -m32 运行指令：./a.out 编译器版本：Docker 镜像 ustclug/debian:10 中 apt update && apt -y upgrade && apt install -y gcc=4:8.3.0-1 gcc-multilib=4:8.3.0-1 的版本 轻度失忆 编译后 ELF 文件的 .data 和 .rodata 段会被清零。 连接题目：nc {target_ip} 10051 或网页终端 判题脚本：下载 记忆清除 编译后 ELF 文件的 .text 段会被清零。 连接题目：nc {target_ip} 10061 或网页终端 判题脚本：下载 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Objective

Reproduce the documented solution for Amnesia and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 轻度失忆
- 记忆清除
- 记忆清除 (command 2)

## Tools

netcat, gdb, objdump, file, docker

## Phases

### analysis: 轻度失忆

这一问难度还是非常低的。如果直接写 printf("Hello, world!\n"); ，是以一个只读的字符串为参数（传递头指针），因此该字符串会被分配到 .rodata 段，进而被清除。程序不会输出任何内容也不会崩溃，因为清零之后相当于指针直接指向 \0，输出长度为 0 的字符串。 那只要不用字符串就好了。一个函数中 char 字符（其实和 int 也没什么差别）则会被分配到栈上，不会受到影响，即使是常数。 汇编中这种常数通常用加载立即数指令等完成，而对于一些浮点数等，从 .rodata 固定内存地址中加载而不是将数值写在汇编指令中也是可能的。* 于是猜一下就出来的答案： ~~不知道为什么做出来的人这么少。~~

```c
#include 

int main(void) {
	putchar('H');
	putchar('e');
	putchar('l');
	putchar('l');
	putchar('o');
	putchar(',');
	putchar(' ');
	putchar('w');
	putchar('o');
	putchar('r');
	putchar('l');
	putchar('d');
	putchar('!');
	putchar('\n');
    return 0;
}
```

### analysis: 记忆清除

第二问还是有些 tricky 的，出题人也不了解一般的 binary hacking 过程，所以多半会有更好地解法。并且解法和编译器版本有关。 .text 段是代码，清零了就没有代码执行了，所以如果不做特殊处理多半会 Segmentation Fault。 如果通过 gdb 等跟踪，会发现程序会运行到 .text 段结束才崩溃：清零后的段会被当成 nop 指令正常执行，直到 .text 结束。那么一个自然的思路就是，在 .text 结束之后的部分加入一段输出字符串的代码。 尽管如此，就算紧接着 .text 的就是用户可以操控的数据段，也是不行的，因为数据段是没有执行权限的。readelf 输出可见，.text 段权限为 AX，.rodata 段权限为 A，.data 段权限为 WA。 另一个思路是让程序的入口地址不在 .text 段，或将 .text 段改名，或覆盖程序结束后 .fini 段的函数等等，但似乎不依靠外界的链接脚本（不过，如果有链接脚本那能干的事情就多了）或 crt0.o 这并不容易实现。 那么仅仅有一个 .c 程序文件，能干什么呢？用 C elf section con

Documented artifact:
Disassembly of section .text2:

00001201 :
	1201:	53                   	push   %ebx
    1202:	83 ec 14             	sub    $0x14,%esp
    1205:	e8 96 fe ff ff       	call   10a0 
    120a:	81 c3 f6 2d 00 00    	add    $0x2df6,%ebx
    1210:	8d 83 08 e0 ff ff    	lea    -0x1ff8(%ebx),%eax
    1216:	50                   	push   %eax
    1217:	e8 14 fe ff ff       	call   1030 
    121c:	83 c4 18             	add    $0x18,%esp
    121f:	5b                   	pop    %ebx
    1220:	c3                   	ret

### analysis: 记忆清除 (command 2)

第二问还是有些 tricky 的，出题人也不了解一般的 binary hacking 过程，所以多半会有更好地解法。并且解法和编译器版本有关。 .text 段是代码，清零了就没有代码执行了，所以如果不做特殊处理多半会 Segmentation Fault。 如果通过 gdb 等跟踪，会发现程序会运行到 .text 段结束才崩溃：清零后的段会被当成 nop 指令正常执行，直到 .text 结束。那么一个自然的思路就是，在 .text 结束之后的部分加入一段输出字符串的代码。 尽管如此，就算紧接着 .text 的就是用户可以操控的数据段，也是不行的，因为数据段是没有执行权限的。readelf 输出可见，.text 段权限为 AX，.rodata 段权限为 A，.data 段权限为 WA。 另一个思路是让程序的入口地址不在 .text 段，或将 .text 段改名，或覆盖程序结束后 .fini 段的函数等等，但似乎不依靠外界的链接脚本（不过，如果有链接脚本那能干的事情就多了）或 crt0.o 这并不容易实现。 那么仅仅有一个 .c 程序文件，能干什么呢？用 C elf section con

```text
#include 
char Format[]="Hello, world!\n";
int main3(void){
	asm(".byte 0;"
		"movl $Format,(%esp);"
		"call printf;"
		"movl $0, (%esp);"
		"call fflush;"
		"movl $0, (%esp);"
		"call _exit;");
}
extern int main3(void) __attribute__ ((section (".text2")));
int main() {}
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/Amnesia/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/Amnesia/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
