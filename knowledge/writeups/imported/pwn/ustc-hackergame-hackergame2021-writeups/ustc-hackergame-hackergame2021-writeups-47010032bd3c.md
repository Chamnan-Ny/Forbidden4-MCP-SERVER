# Amnesia

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C0DB2DE9E2A97341`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/cvhc/Amnesia.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/cvhc/Amnesia.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Unknown
**Difficulty:** 

## Description

同官方题解，用 putchar 一个一个字母输出，这样字符都是内嵌到指令（.text 段）里的，不会被清除。

## Concept

同官方题解，用 putchar 一个一个字母输出，这样字符都是内嵌到指令（.text 段）里的，不会被清除。

## Objective

Reproduce the documented solution for Amnesia and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 重度失忆
- 重度失忆 (command 2)

## Tools

objdump

## Phases

### analysis: 重度失忆

objdump 观察一下清零后的 binary，.text 段指令全变 00 00 add %al,(%eax)，不仅你写的 main 没了，甚至整个 crt0 都被擦了。这个指令本身无害，程序是一路 fallthrough 到下一个段 .fini 才崩溃的。这个段也是放代码的，只有个链接 crt0 时塞进来的 _fini 函数： 自然的想法是能不能在 .text 后面塞一点代码，让程序 fallthrough 到我们加的代码。比如可以替换掉 _fini 这个函数，或者在它前面加一个函数。搜索了一下，用 attribute((section(".段名称"))) 就可以在指定段添加任意 payload，但不操纵 linker 似乎就没办法覆盖掉 GCC 插在最前面的 _fini 函数。 后来又研究 Linux 程序的启动流程，琢磨有什么能在程序进 _start 或 main 前插代码的机制。知道了 GCC 里能给函数加 attribute((constructor)) 以及 attribute((destructor)) 属性，然后这些函数就会在进入 main 之前或之后执行。其原理是

Documented artifact:
Disassembly of section .text:

00001060 :
        ...
......
000012e5 :
    12e5:       00 00                   add    %al,(%eax)
        ...

Disassembly of section .fini:

000012ec :
    12ec:       f3 0f 1e fb             endbr32 
    12f0:       53                      push   %ebx
    12f1:       83 ec 08                sub    $0x8,%esp
    12f4:       e8 a7 fd ff ff          call   10a0 
    12f9:       81 c3 07 2d 00 00       add    $0x2d07,%ebx
    12ff:       83 c4 08                add    $0x8,%esp
    1302:       5b                      pop    %ebx
    1303:       c3                      ret

### analysis: 重度失忆 (command 2)

objdump 观察一下清零后的 binary，.text 段指令全变 00 00 add %al,(%eax)，不仅你写的 main 没了，甚至整个 crt0 都被擦了。这个指令本身无害，程序是一路 fallthrough 到下一个段 .fini 才崩溃的。这个段也是放代码的，只有个链接 crt0 时塞进来的 _fini 函数： 自然的想法是能不能在 .text 后面塞一点代码，让程序 fallthrough 到我们加的代码。比如可以替换掉 _fini 这个函数，或者在它前面加一个函数。搜索了一下，用 attribute((section(".段名称"))) 就可以在指定段添加任意 payload，但不操纵 linker 似乎就没办法覆盖掉 GCC 插在最前面的 _fini 函数。 后来又研究 Linux 程序的启动流程，琢磨有什么能在程序进 _start 或 main 前插代码的机制。知道了 GCC 里能给函数加 attribute((constructor)) 以及 attribute((destructor)) 属性，然后这些函数就会在进入 main 之前或之后执行。其原理是

```c
// 一段在栈上塞字符串然后调用 sys_write 输出的 shellcode
// 可以嵌汇编，但我测试其他段的时候转成 shellcode 了，后来也没有改回来
const char _main[] __attribute__((section(".init"))) = \
    "\x68\x21\x0a\x00\x00"
    "\x68\x6f\x72\x6c\x64"
    "\x68\x6f\x2c\x20\x77"
    "\x68\x48\x65\x6c\x6c"
    "\x89\xe1"
    "\xba\x0e\x00\x00\x00"
    "\xbb\x01\x00\x00\x00"
    "\xb8\x04\x00\x00\x00"
    "\xcd\x80"
    "\xbb\x00\x00\x00\x00"
    "\xb8\x01\x00\x00\x00"
    "\xcd\x80";

void (*funcptr)(void) __attribute__((section(".preinit_array"))) = _main;

int main() {
    return -1;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/cvhc/Amnesia.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/cvhc/Amnesia.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
