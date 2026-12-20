# 0x01 总结

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B8E09252610FC97`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/lyq1996/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/lyq1996/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

不是太难，.data放初始化的全局变量，.rodata放只读常量。所以申请几个栈上的int变量，然后给int变量赋值，memcpy到堆上，再printf即可。

## Concept

不是太难，.data放初始化的全局变量，.rodata放只读常量。所以申请几个栈上的int变量，然后给int变量赋值，memcpy到堆上，再printf即可。

## Objective

Reproduce the documented solution for 0x01 总结 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 轻度失忆
- 重度失忆

## Tools

curl, pwntools, objdump, file, git

## Phases

### analysis: 轻度失忆

不是太难，.data放初始化的全局变量，.rodata放只读常量。所以申请几个栈上的int变量，然后给int变量赋值，memcpy到堆上，再printf即可。

```text
#include 
#include 
#include 

int main()
{
        int a = 0x6c6c6548;     /* Hell  */
        int b = 0x77202c6f;     /* o, w  */
        int c = 0x646c726f;     /* orld  */
        int d = 0x00000021;     /* !\0   */

        char *str = (char *)malloc(16);
        memcpy(str, &a, 4);
        memcpy(str + 4, &b, 4);
        memcpy(str + 8, &c, 4);
        memcpy(str + 12, &d, 4);

        printf(str);
        return 0;
}
```

### analysis: 重度失忆

这题要debug，把.text段清空后，_start函数没了。。（这程序不直接残疾了吗？） 一开始我想能不能把_start函数移到别的段，比如这样attribute((section("my_section")))。但这样_start符号重定义了，不加-nostartfiles编译选项时编译器不给过，编译选项又改不了，所以这样不行。 然后又想着能不能覆盖.fini段，但是更改不了编译脚本，不行。 最后debug了一下清空了.text段的程序，意外发现一直走到.fini段才段错误。恍然大悟，0000反汇编虽然是add byte ptr [eax], al，但似乎对程序运行没有什么影响.... 所以，把函数放到.fini段之前，.text段之后，然后坐等程序执行到这个函数，不就行了吗？ 但一开始直接写存在别的section的函数，还是会Segmentation Fault，因为会调用.text段的x86.get_pc_trunk.bx，上去再下来Segmentation Fault。 想了很久，试了内联汇编，发现不会调用x86.get_pc_trunk.bx了。如下： 但还是Segment

```text
#include 
#include 

/*
void __attribute__((section("magic_section"))) none() {
    ;
}
*/

void __attribute__((section("magic_section"))) main() {
        __asm__(
            "push $0x21\n"
            "push $0x646c726f\n"
            "push $0x77202c6f\n"
            "push $0x6c6c6548\n"
            "mov $4, %eax\n"
            "mov $1, %ebx\n"
            "mov %esp, %ecx\n"
            "mov $0xd, %edx\n"
            "int $0x80\n"

            "movl $1, %eax\n"
            "movl $0, %ebx\n"
            "int $0x80\n"
        );
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/lyq1996/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/lyq1996/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
