# 片上系统

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1FD986D7C19D1626`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/片上系统/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/片上系统/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：引导扇区（200）+ 操作系统（300） 你的室友在学习了计算机组成原理之后沉迷 RISC-V 软核开发。 RISC-V，是一个近年来兴起的开放指令集架构。 软核，意思是这个 RISC-V CPU（如果能称之为 CPU 的话）是在 FPGA 等可编程芯片中运行的（而不是在真正硅片上固定的物理电路）。同时，CPU 需要的外部硬件，如字符打印、图像显示、LED 点灯等等，均需要自己用硬件描述语言编写（而不像单片机等设备开发时只要调用库函数就可以了）。有些人会选择已经实现好的开源部件和处理器，组合定制成为一套片上系统（System on Chip, SoC），用于嵌入式开发、工业控制或个人娱乐等目的。而另外一些失去理智的人们则选择以一己之力，从零开始编写自己的 CPU 和外设，并企图用自己几个月摸鱼摸出的处理器与嵌入式大厂数十年的积累抗衡，尽管 Ta 们的 CPU 通常性能不如 i386、没有异常处理、甚至几十个周期才能完成一条指令，而外设也通常仅限于串口和几个屈指可数的 LED 灯。 最近，你听说室友在 SD 卡方面取得了些进展。在他日复一日的自言自语中，你逐渐了解到这个由他一个人自主研发的片上系统现在已经可以从 SD 卡启动：先由“片上 ROM 中的固件”加载并运行 SD 卡第一个扇区中的“引导程序”，之后由这个“引导程序”从 SD 卡中加载“操作系统”。而这个“操作系统”目前能做的只是向“串口”输出一些字符。 同时你听说，这个并不完善的 SD 卡驱动只使用了 SD 卡的 SPI 模式，而传输速度也是低得感人。此时你突然想到：如果速度不快的话，是

## Concept

题目分类：binary 题目分值：引导扇区（200）+ 操作系统（300） 你的室友在学习了计算机组成原理之后沉迷 RISC-V 软核开发。 RISC-V，是一个近年来兴起的开放指令集架构。 软核，意思是这个 RISC-V CPU（如果能称之为 CPU 的话）是在 FPGA 等可编程芯片中运行的（而不是在真正硅片上固定的物理电路）。同时，CPU 需要的外部硬件，如字符打印、图像显示、LED 点灯等等，均需要自己用硬件描述语言编写（而不像单片机等设备开发时只要调用库函数就可以了）。有些人会选择已经实现好的开源部件和处理器，组合定制成为一套片上系统（System on Chip, SoC），用于嵌入式开发、工业控制或个人娱乐等目的。而另外一些失去理智的人们则选择以一己之力，从零开始编写自己的 CPU 和外设，并企图用自己几个月摸鱼摸出的处理器与嵌入式大厂数十年的积累抗衡，尽管 Ta 们的 CPU 通常性能不如 i386、没有异常处理、甚至几十个周期才能完成一条指令，而外设也通常仅限于串口和几个屈指可数的 LED 灯。 最近，你听说室友在 SD 卡方面取得了些进展。在他日复一日的自言自语中，你逐渐了解到这个由他一个人自主研发的片上系统现在已经可以从 SD 卡启动：先由“片上 ROM 中的固件”加载并运行 SD 卡第一个扇区中的“引导程序”，之后由这个“引导程序”从 SD 卡中加载“操作系统”。而这个“操作系统”目前能做的只是向“串口”输出一些字符。 同时你听说，这个并不完善的 SD 卡驱动只使用了 SD 卡的 SPI 模式，而传输速度也是低得感人。此时你突然想到：如果速度不快的话，是

## Objective

Reproduce the documented solution for 片上系统 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目描述
- 前言
- 获取“引导扇区”和“操作系统”的固件
- 操作系统 —— 逆向部分

## Tools

python, objdump, file, ida

## Phases

### analysis: 题目描述

题目分类：binary 题目分值：引导扇区（200）+ 操作系统（300） 你的室友在学习了计算机组成原理之后沉迷 RISC-V 软核开发。 RISC-V，是一个近年来兴起的开放指令集架构。 软核，意思是这个 RISC-V CPU（如果能称之为 CPU 的话）是在 FPGA 等可编程芯片中运行的（而不是在真正硅片上固定的物理电路）。同时，CPU 需要的外部硬件，如字符打印、图像显示、LED 点灯等等，均需要自己用硬件描述语言编写（而不像单片机等设备开发时只要调用库函数就可以了）。有些人会选择已经实现好的开源部件和处理器，组合定制成为一套片上系统（System on Chip, SoC），用于嵌入式开发、工业控制或个人娱乐等目的。而另外一些失去理智的人们则选择以一己之力，从零开始编写自己的 CPU 和外设，并企图用自己几个月摸鱼摸出的处理器与嵌入式大厂数十年的积累抗衡，尽管 Ta 们的 CPU 通常性能不如 i386、没有异常处理、甚至几十个周期才能完成一条指令，而外设也通常仅限于串口和几个屈指可数的 LED 灯。 最近，你听说室友在 SD 卡方面取得了些进展。在他日复一日的自言自语中，

**Expected:** LED: ON
Memory: OK

### analysis: 前言

这一部分由 regymm 编写。 今年的硬件题，背景就是组成原理经常涉及的 FPGA 上 RISC-V 开发。这种经常被称为“造轮子”、“创”、“造机”、“灵车”的行为是非常有趣的。但是请谨慎入坑，从购买第一块 FPGA 开发板到混迹二手市场使用回收芯片自制 PCB 并拥有十多块各种厂商的 FPGA 灵车板子只需要不到一年的时间；从无害的组成原理学习到滑入无法与现代科技共存的深渊也只有一步之遥。 表情包来自网络： 题目是逻辑分析仪抓取的 SD 卡信号，并且题目中说了只使用了 SPI 模式，那先了解一下这是什么意思。 SD 卡是一种非常 low 的存储设备，使用的协议（指硬件上的协议，类似于 USB）也很简单。这里描述了 SD 卡（以及 microSD 卡，SD 卡的诸多分类这里就不说了）的 pinout。其中提到的 SD 和 SPI 字样就是 SD 卡的两种工作模式：速度较高的 SD 模式和速度较低但更简单的 SPI 模式。实现这个低速的 SPI 模式几乎是 SD 卡标准的硬性要求，因为 SD 卡标准在设计的时候就考虑到了作为极低端嵌入式设备存储的需求：而有了 SPI 之后，所有支持

Documented artifact:
$ tail -n 2 a.txt
for i in data:
	print(chr(i), end="")
$ python3 a.txt
7 Áÿï7 go@· ¨
             · ¥G
· ¯G
    · ®
       · ¨Ç     p§ãþ# ¯# Î§¦GG#.×þãg   <REDACTED_FLAG>%

### analysis: 获取“引导扇区”和“操作系统”的固件

这一部分由 regymm 编写。 根据题目描述第一扇区首部是 bootloader，负责加载后面的”操作系统“，那我们自然也许要读取后面的扇区内容。 但遗憾的是不知为何后面的数据没有被正确解析，这个原因我也不很清楚，我猜测的原因是，在我的 Verilog 驱动中，SD 卡指令的 CRC 并没有被正确维护（因为偷懒），SD 卡并不在乎这一点，但有可能 PulseView 的协议解析比较挑剔。 于是我们只能导出整个 MISO 并手动筛选，这也并不困难。在读 sector 指令发出后，MISO 第一次为 0 的字节表示数据开始传输，后面紧接着 512 字节就是扇区内容。很明显这个 SD 卡驱动并没有一次 burst 读取多个扇区。 得到扇区之后就可以分析其内容了。因为我不是反汇编高手，就简单说说。 使用 riscv32-unknown-elf-objdump -D -m riscv -b binary -d sector.img 对“引导程序”进行反汇编。 应该不难看出先加载并操作了 0x96000000 附近的地址，0x20001000 附近的地址被写入，最后跳转到了 0x20001000

Documented artifact:
0000000000000000 :
       0:	37011020          	lui	sp,0x20100
       4:	1301c1ff          	addi	sp,sp,-4 # 0x200ffffc
       8:	ef000001          	jal	ra,0x18
       c:	37150020          	lui	a0,0x20001
      10:	67000500          	jr	a0 # 0x20001000
      14:	6f004000          	j	0x18
      18:	b7070020          	lui	a5,0x20000
      1c:	83a8870b          	lw	a7,184(a5) # 0x200000b8
      20:	b7070020          	lui	a5,0x20000
      24:	83a5470a          	lw	a1,164(a5) # 0x200000a4
      28:	b7070020          	lui	a5,0x20000
      2c:	03af470b          	lw	t5,180(a5) # 0x200000b4
      30:	b7070020          	lui	a5,0x20000
      34:	83ae070b          	lw	t4,176(a5) # 0x200000b0
      38:	b7070020          	lui	a5,0x20000
      3c:	03a8c709          	lw	a6,156(a5) # 0x2000009c
      40:	13051000          	li	a0,1
      44:	13860820          	addi	a2,a7,512
      48:	130e1000          	li	t3,1
      4c:	13037000          	li	t1,7
      50:	83a70500          	lw	a5

### analysis: 操作系统 —— 逆向部分

这一部分由 忧郁沙茶 编写。 在这里说明一下，我不是专门做逆向的，水平非常业余，对硬件也没啥研究，如果表述上有错误的地方，请各位 dalao 轻喷。 我们这里假定，你已经从 SD 卡中 dump 出完整的"操作系统"。我所使用的逆向工具是 IDA Pro 7.7，逆向在 Windows 11 下完成。 你需要一个 RISC-V 指令集参考手册。RISC-V 官方提供了一个 PDF 版本的参考手册，它的链接是：。不过这个参考手册或许太过笨重，因为我们实际上只需要知道少量的指令就能够解决此题。 由于这个"操作系统"并不是 ELF 文件，而是裸的 RISC-V Shellcode，并且在入手这题时，我对这个"操作系统"的一些性质完全没有了解，仅知道它是 RISC-V 指令集，我考虑先随意做一些设置，得到初步的反汇编结果，进行分析，获取更多信息之后再确定其他设置。 第一次载入"操作系统"时，我直接使用了默认设置（ImageBase 为 0x0，File Offset 也为 0x0）： 载入文件之后，我们猜测 0x0 处即为 EntryPoint，尝试在 0x0 处反汇编，按下 c 键： 分析结

```nasm
ROM:00000000 37 01 10 20 13 01 C1 FF       li              sp, 200FFFFCh
ROM:00000008 EF 00 40 06                   jal             sub_6C
```

**Expected:** LED: ON
Memory: OK

### analysis: 操作系统 —— 逆向部分 (command 2)

这一部分由 忧郁沙茶 编写。 在这里说明一下，我不是专门做逆向的，水平非常业余，对硬件也没啥研究，如果表述上有错误的地方，请各位 dalao 轻喷。 我们这里假定，你已经从 SD 卡中 dump 出完整的"操作系统"。我所使用的逆向工具是 IDA Pro 7.7，逆向在 Windows 11 下完成。 你需要一个 RISC-V 指令集参考手册。RISC-V 官方提供了一个 PDF 版本的参考手册，它的链接是：。不过这个参考手册或许太过笨重，因为我们实际上只需要知道少量的指令就能够解决此题。 由于这个"操作系统"并不是 ELF 文件，而是裸的 RISC-V Shellcode，并且在入手这题时，我对这个"操作系统"的一些性质完全没有了解，仅知道它是 RISC-V 指令集，我考虑先随意做一些设置，得到初步的反汇编结果，进行分析，获取更多信息之后再确定其他设置。 第一次载入"操作系统"时，我直接使用了默认设置（ImageBase 为 0x0，File Offset 也为 0x0）： 载入文件之后，我们猜测 0x0 处即为 EntryPoint，尝试在 0x0 处反汇编，按下 c 键： 分析结

```nasm
ROM:0000006C                               sub_6C:                                 # CODE XREF: ROM:00000008↑p
ROM:0000006C                               ...                                     ; 这里省略了一些栈中的变量
ROM:0000006C B7 17 00 20 83 A7 47 49       lw              a5, 20001494h
ROM:00000074 37 17 00 20 03 25 87 48       lw              a0, 20001488h, a4
ROM:0000007C 13 01 01 FD                   addi            sp, sp, -30h
ROM:00000080 23 24 81 02                   sw              s0, 24h+var_s4(sp)
ROM:00000084 23 22 91 02                   sw              s1, 24h+var_s0(sp)
ROM:00000088 23 26 11 02                   sw              ra, 24h+var_s8(sp)
ROM:0000008C 13 07 10 00                   li              a4, 1
ROM:00000090 23 A0 E7 00                   sw              a4, 0(a5)
ROM:00000094 93 07 F0 FF                   li              a5, -1
ROM:00000098 23 2C F5 00                   sw              a5, 18h(a0)
ROM:0000009C B7 14 00 20                   lui             s1, 20001h
ROM:000000A0 37 14 00 20                   lui             s0, 20001h
ROM:000000A4 23 2E F5 00                   sw              a5, 1Ch(a0)
ROM:000000A8 03 A7 84 49                   lw              a4, 498h(s1)
ROM:000000AC 03 28 C4 49                   lw              a6, 49Ch(s0)
ROM:000000B0 23 20 F5 02                   sw              a5, 20h(a0)
ROM:000000B4 B7 16 00 20                   lui             a3, 20001h
ROM:000000B8 23 22 F5 02                   sw              a5, 24h(a0)
ROM:000000BC 93 86 56 44                   addi            a3, a3, 445h
ROM:000000C0 13 06 C0 04                   li              a2, 4Ch # 'L'
```

**Expected:** LED: ON
Memory: OK

### analysis: 操作系统 —— 逆向部分 (command 3)

这一部分由 忧郁沙茶 编写。 在这里说明一下，我不是专门做逆向的，水平非常业余，对硬件也没啥研究，如果表述上有错误的地方，请各位 dalao 轻喷。 我们这里假定，你已经从 SD 卡中 dump 出完整的"操作系统"。我所使用的逆向工具是 IDA Pro 7.7，逆向在 Windows 11 下完成。 你需要一个 RISC-V 指令集参考手册。RISC-V 官方提供了一个 PDF 版本的参考手册，它的链接是：。不过这个参考手册或许太过笨重，因为我们实际上只需要知道少量的指令就能够解决此题。 由于这个"操作系统"并不是 ELF 文件，而是裸的 RISC-V Shellcode，并且在入手这题时，我对这个"操作系统"的一些性质完全没有了解，仅知道它是 RISC-V 指令集，我考虑先随意做一些设置，得到初步的反汇编结果，进行分析，获取更多信息之后再确定其他设置。 第一次载入"操作系统"时，我直接使用了默认设置（ImageBase 为 0x0，File Offset 也为 0x0）： 载入文件之后，我们猜测 0x0 处即为 EntryPoint，尝试在 0x0 处反汇编，按下 c 键： 分析结

```nasm
ROM:20001450 4D                            .byte  4Dh # M
ROM:20001451 65                            .byte  65h # e
ROM:20001452 6D                            .byte  6Dh # m
ROM:20001453 6F                            .byte  6Fh # o
ROM:20001454 72                            .byte  72h # r
ROM:20001455 79                            .byte  79h # y
ROM:20001456 3A                            .byte  3Ah # :
ROM:20001457 20                            .byte  20h
ROM:20001458 00                            .byte    0
```

**Expected:** LED: ON
Memory: OK

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/片上系统/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/片上系统/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
