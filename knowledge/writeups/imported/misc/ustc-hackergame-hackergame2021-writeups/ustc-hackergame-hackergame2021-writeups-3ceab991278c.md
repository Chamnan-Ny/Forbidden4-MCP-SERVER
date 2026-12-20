# 外星人的音游掌机

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09E76E6EBBFB27DD`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/外星人的音游掌机/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/外星人的音游掌机/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：300 题目链接：src/ice40_files.zip 一块带着四个开关、一个 LED、一个串口、和一块 iCE40-HX1K-TQ144 FPGA 芯片的电路板。以纳秒量级的速度正确地按动开关，LED 会亮起，同时串口会输出 flag。 你记下了存储在 Flash 中 FPGA 的比特流（bitstream.bin）和电路板的接线（constraint.pcf）。 完成本题并不需要任何硬件设备。

## Concept

题目分类：binary 题目分值：300 题目链接：src/ice40_files.zip 一块带着四个开关、一个 LED、一个串口、和一块 iCE40-HX1K-TQ144 FPGA 芯片的电路板。以纳秒量级的速度正确地按动开关，LED 会亮起，同时串口会输出 flag。 你记下了存储在 Flash 中 FPGA 的比特流（bitstream.bin）和电路板的接线（constraint.pcf）。 完成本题并不需要任何硬件设备。

## Objective

Reproduce the documented solution for 外星人的音游掌机 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- 题解 (command 2)
- 题解 (command 3)

## Phases

### analysis: 题解

（认识出题人的同学应该已经猜到是谁出的题了） 你需要数字电路、Verilog 和 FPGA 的基本知识。可以参考 Vlab 上的实验课程资料。 首先，既然是 FPGA 逆向，就先找找工具链吧。不难发现，Lattice 的 iCE40 系列是最早有开源工具链和比特流分析的 FPGA 了。先安装 Project IceStorm，其实只需要 IceStorm Tools 就可以了，正向编译工具不需要。 阅读网站上能看懂的部分，发现有 icebox_vlog 可以将比特流直接解释成内部布线形式的 Verilog 代码。我们需要的就是这个东西。 然后此处需要一个脑洞：就是，应该直接分析从 BTN 到 LED 部分的逻辑，而不是分析整个 UART 发送器的逻辑，或是尝试直接找出 flag。后者完全可行，但多半非常繁琐困难。 那么，打开这个逆向出来的 Verilog 文件，开始从 LED 倒推，直到用户输入。无聊但几分钟就可以搞定。 我们需要让 LED 亮起来。 这个式子由三个条件组成： 先看比较简单的 n15 和 n223： 这个是非常明显的组合逻辑，需要 btn3 持续为高点平，btn4 持续

Documented artifact:
iceunpack bitstream.bin bitstream.rev.asc
icebox_vlog -p constraint.pcf  bitstream.rev.asc > reverse.v

**Expected:** yosys -p 'synth_ice40 -top top -blif example.blif' uart.v
arachne-pnr -d 1k -o example.asc -p constraint.pcf example.blif
icepack example.asc bitstream.bin

### analysis: 题解 (command 2)

（认识出题人的同学应该已经猜到是谁出的题了） 你需要数字电路、Verilog 和 FPGA 的基本知识。可以参考 Vlab 上的实验课程资料。 首先，既然是 FPGA 逆向，就先找找工具链吧。不难发现，Lattice 的 iCE40 系列是最早有开源工具链和比特流分析的 FPGA 了。先安装 Project IceStorm，其实只需要 IceStorm Tools 就可以了，正向编译工具不需要。 阅读网站上能看懂的部分，发现有 icebox_vlog 可以将比特流直接解释成内部布线形式的 Verilog 代码。我们需要的就是这个东西。 然后此处需要一个脑洞：就是，应该直接分析从 BTN 到 LED 部分的逻辑，而不是分析整个 UART 发送器的逻辑，或是尝试直接找出 flag。后者完全可行，但多半非常繁琐困难。 那么，打开这个逆向出来的 Verilog 文件，开始从 LED 倒推，直到用户输入。无聊但几分钟就可以搞定。 我们需要让 LED 亮起来。 这个式子由三个条件组成： 先看比较简单的 n15 和 n223： 这个是非常明显的组合逻辑，需要 btn3 持续为高点平，btn4 持续

Documented artifact:
module chip (input clk, input btn1, output tx, output led, input btn2, input btn3, input btn4);
wire led;
assign led = n357;
wire n357;
assign n357 = (n218 ? (n15 ? (n223 ? !btn2 : btn2) : 1'b0) : 1'b0);

wire n15;
assign n15 = n456;
wire n456;
assign n456 = (btn3 ? !btn4 : 1'b0);

reg n223 = 0;
always @(posedge clk) if (1'b1) n223 <= 1'b0 ? 1'b0 : n359;
wire n359;
assign n359 = btn2;

wire n218;
assign n218 = n264;
wire n264;
assign n264 = (n222 ? (n221 ? (n220 ? !n219 : 1'b0) : 1'b0) : 1'b0);
reg n222 = 0;
always @(posedge clk) if (btn1) n222 <= 1'b0 ? 1'b0 : n266;
reg n221 = 0;
always @(posedge clk) if (btn1) n221 <= 1'b0 ? 1'b0 : n347;
reg n220 = 0;
always @(posedge clk) if (btn1) n220 <= 1'b0 ? 1'b0 : n435;
reg n219 = 0;
always @(posedge clk) if (btn1) n219 <= 1'b0 ? 1'b0 : n289;
wire n266;
assign n266 = (n225 ? !n222 : n222);
wire n225;
assign n225 = (1'b0 & n221) | ((1'b0 | n221) & n224);
wire n224;
assign n224 = (1'b0 & n219) | ((1'b0 | n219) & n233);
wir

**Expected:** yosys -p 'synth_ice40 -top top -blif example.blif' uart.v
arachne-pnr -d 1k -o example.asc -p constraint.pcf example.blif
icepack example.asc bitstream.bin

### analysis: 题解 (command 3)

（认识出题人的同学应该已经猜到是谁出的题了） 你需要数字电路、Verilog 和 FPGA 的基本知识。可以参考 Vlab 上的实验课程资料。 首先，既然是 FPGA 逆向，就先找找工具链吧。不难发现，Lattice 的 iCE40 系列是最早有开源工具链和比特流分析的 FPGA 了。先安装 Project IceStorm，其实只需要 IceStorm Tools 就可以了，正向编译工具不需要。 阅读网站上能看懂的部分，发现有 icebox_vlog 可以将比特流直接解释成内部布线形式的 Verilog 代码。我们需要的就是这个东西。 然后此处需要一个脑洞：就是，应该直接分析从 BTN 到 LED 部分的逻辑，而不是分析整个 UART 发送器的逻辑，或是尝试直接找出 flag。后者完全可行，但多半非常繁琐困难。 那么，打开这个逆向出来的 Verilog 文件，开始从 LED 倒推，直到用户输入。无聊但几分钟就可以搞定。 我们需要让 LED 亮起来。 这个式子由三个条件组成： 先看比较简单的 n15 和 n223： 这个是非常明显的组合逻辑，需要 btn3 持续为高点平，btn4 持续

Documented artifact:
assign led = n357;
assign n357 = (n218 ? (n15 ? (n223 ? !btn2 : btn2) : 1'b0) : 1'b0);

**Expected:** yosys -p 'synth_ice40 -top top -blif example.blif' uart.v
arachne-pnr -d 1k -o example.asc -p constraint.pcf example.blif
icepack example.asc bitstream.bin

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/外星人的音游掌机/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/外星人的音游掌机/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
