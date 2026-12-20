# ARM

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0FE8682E49A0E310`
> Repository: ctf-wiki/ctf-wiki
> Original path: docs/zh/docs/assembly/arm/readme.md
> Source: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/assembly/arm/readme.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Wiki
**Difficulty:** 

## Description

LDM为: 多寄存器“内存取”指令 IA表示每次LDM指令结束之后R0增加1个字 最终结果为R1 = [R0], R1 = [R0+#4], R1 = [R0+#8], R1 = [R0+#0xC]

## Concept

LDM为: 多寄存器“内存取”指令 IA表示每次LDM指令结束之后R0增加1个字 最终结果为R1 = [R0], R1 = [R0+#4], R1 = [R0+#8], R1 = [R0+#0xC]

## Objective

Reproduce the documented solution for ARM and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 4. 相对寻址
- 1. B跳转指令
- 2. BL跳转指令
- 3. BX带状态切换的跳转指令

## Tools

radare2

## Phases

### analysis: 4. 相对寻址

Perform the documented 4. 相对寻址 step.

Documented artifact:
以当前程序计数器PC的当前值为基地址，将标号标记位置为偏移量，两者相加得
到有效地址。

BL NEXT
    ...        
NEXT:
    ...

### analysis: 1. B跳转指令

Perform the documented 1. B跳转指令 step.

Documented artifact:
结构 B{cond} label    
直接跳走，如`BNE LABEL`

### analysis: 2. BL跳转指令

Perform the documented 2. BL跳转指令 step.

Documented artifact:
结构 <REDACTED_FLAG> label    
执行BL指令时，若条件满足，则首先将当前指令的下一条指令的地址赋值给R14寄存器(LR)，然
后跳转到label标记的地址处继续执行。一般用在过程调用中，过程结束之后通过`MOV PC, LR`返回

### analysis: 3. BX带状态切换的跳转指令

如下:

Documented artifact:
结构 <REDACTED_FLAG>Rm   
当执行BX指令时，如果条件满足，会判断Rm寄存器的位[0]是否为1，如果是1则会在跳转时自动将CPSR寄存器的T标志位置为1,并将目标位置处的指令解析为Thumb指令，相反，若Rm寄存器的位[0]为0，则将CPSR寄存器的T标志位复位，同时将目标位置的指令解析为arm指令。

### analysis: 3. BX带状态切换的跳转指令 (command 2)

如下:

Documented artifact:
ADR R0, thumbcode + 1
BX R0       @跳转到thumbcode。并且处理器运行为thumb模式
thumbcode:
.code 16

### analysis: 4.BLX带链接和状态切换的跳转指令

Perform the documented 4.BLX带链接和状态切换的跳转指令 step.

Documented artifact:
结构 <REDACTED_FLAG>Rm
BLX指令集合了BL和BX的功能，在BX的功能上同时保存返回地址到R14(LR)

### analysis: `LDR`

将内存中的数据放入到寄存器中 指令示例：

**Expected:** LDRH R0，[R1]         ；将存储器地址为R1的半字数据读入寄存器R0，并将R0的高16位清零。
LDRH R0，[R1，＃8]    ；将存储器地址为R1＋8的半字数据读入寄存器R0，并将R0的高16位清零。
LDRH R0，[R1，R2]    ；将存储器地址为R1＋R2的半字数据读入寄存器R0，并将R0的高16位清零。

### analysis: `LDM`

该指令是将内存中堆栈内的数据，批量的赋值给寄存器，即是出栈操作。 特别注意, ! 为可选后缀。如果有 ! 则最终地址会写回到Rn寄存器

Documented artifact:
<REDACTED_FLAG>{cond}Rn{!}reglist

### analysis: `STM`

STM将一个寄存器列表的数据存储到指定的地址单元中。格式如下

Documented artifact:
<REDACTED_FLAG>{cond}Rn{!}reglist

### analysis: `PUSH&&POP`

格式如下： <REDACTED_FLAG>reglist <REDACTED_FLAG>reglist 栈操作指令

Documented artifact:
PUSH {r0,r4-r7}
POP {r0,r4-r7}

## Source

- Repository: `ctf-wiki/ctf-wiki`
- Path: `docs/zh/docs/assembly/arm/readme.md`
- Commit: `22795492eff4b7ffa633a041db5302b03a9120d3`
- URL: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/assembly/arm/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
