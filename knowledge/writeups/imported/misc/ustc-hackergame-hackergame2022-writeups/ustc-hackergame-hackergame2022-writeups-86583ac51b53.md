# 关于 RoboGame 的轮子永远调不准速度这件事》

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44D7EDC7B1F891E0`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/《关于 RoboGame 的轮子永远调不准速度这件事》/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/《关于%20RoboGame%20的轮子永远调不准速度这件事》/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：300 今年，李德川和张修院两位同学报名参加了由淳平粮油店赞助的会员制比赛 RoboGame。 学院为了宣传近期科考领域的重大发现，定今年 RoboGame 的主题是《楼兰古国科考机器人》。 由于现实中楼兰古国的地形地貌漂亮得很啊！需要精细的移动控制，所以这个科考机器人需要使用 0x24 个轮子进行精密操控，这些轮子由下北泽的黑色高级轿车专用智能芯片控制，据说，这张芯片采用的是 8051 架构。另外，这台机器有 114514 个甚至 128 个 I2C 端口可以进行数据传输，其中的一些端口与机器人的某些部件相连接，每个 I2C 端口都以一个 ASCII 字符作为标识。为了降低操控难度，学院下发的机器中只有前十个轮子需要选手自己调速。 可是面对着这台机器，两人面露难色：他们发现，只要固定一个轮子的速度，相邻的两个轮子的速度就会不受控制。 李德川同学不禁发出了“鸭蛋莫鸭蛋”的抱怨。此时，机器内部忽然发出了野兽般的咆哮： “0x24 号，是 EEPROM。” “EEPROM 的话，那么 读取和写入 什么的都有在做吗？” “那是当然啦！输入 指令、端口 和 发送字节长度 以后，如果指令是 写入，写入的第一个字节就是之后读写的页面序号，后面跟的字节就会一个一个一个一个地擦写。上电以后默认操作的页面是第 0 页。” “大人，您写入的高电平都白啦！” “戳啦！EEPROM 嘛！里面存着固件，上电后写入的 1 只能把 EEPROM 中的对应位擦成低电平。由于硬件的奇妙性质，你只有甚至九比特的擦除机会。” 两人对着这台机器给出的提示摸不着头脑。此时，比赛方发来了

## Concept

题目分类：binary 题目分值：300 今年，李德川和张修院两位同学报名参加了由淳平粮油店赞助的会员制比赛 RoboGame。 学院为了宣传近期科考领域的重大发现，定今年 RoboGame 的主题是《楼兰古国科考机器人》。 由于现实中楼兰古国的地形地貌漂亮得很啊！需要精细的移动控制，所以这个科考机器人需要使用 0x24 个轮子进行精密操控，这些轮子由下北泽的黑色高级轿车专用智能芯片控制，据说，这张芯片采用的是 8051 架构。另外，这台机器有 114514 个甚至 128 个 I2C 端口可以进行数据传输，其中的一些端口与机器人的某些部件相连接，每个 I2C 端口都以一个 ASCII 字符作为标识。为了降低操控难度，学院下发的机器中只有前十个轮子需要选手自己调速。 可是面对着这台机器，两人面露难色：他们发现，只要固定一个轮子的速度，相邻的两个轮子的速度就会不受控制。 李德川同学不禁发出了“鸭蛋莫鸭蛋”的抱怨。此时，机器内部忽然发出了野兽般的咆哮： “0x24 号，是 EEPROM。” “EEPROM 的话，那么 读取和写入 什么的都有在做吗？” “那是当然啦！输入 指令、端口 和 发送字节长度 以后，如果指令是 写入，写入的第一个字节就是之后读写的页面序号，后面跟的字节就会一个一个一个一个地擦写。上电以后默认操作的页面是第 0 页。” “大人，您写入的高电平都白啦！” “戳啦！EEPROM 嘛！里面存着固件，上电后写入的 1 只能把 EEPROM 中的对应位擦成低电平。由于硬件的奇妙性质，你只有甚至九比特的擦除机会。” 两人对着这台机器给出的提示摸不着头脑。此时，比赛方发来了

## Objective

Reproduce the documented solution for 关于 RoboGame 的轮子永远调不准速度这件事》 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- 题解 (command 2)

## Tools

netcat

## Phases

### analysis: 题解

本题基于 emu8051 的库搭建了一个 Intel 8051 的环境，固件的代码被加载运行，内容详见 firmware.c 。 8051 的编译工具 sdcc 非常容易获得，如果会使用的话可以极大简化本题分析的难度。在 ubuntu 下 sdcc 可以通过 apt 下载得到，其他发行版类似。 根据提示，0x24 端口里会有可以读写的内容，并且存储在 EEPROM 中。那么首先要绕过端口的数字检测来访问这个端口。在源代码中的 port_to_int8 函数中可以看到检测逻辑的漏洞：只检测了输入的端口数字长度是否为一个字符，但是没判断这个字符是不是数字。因此可以输入任意 ASCII 字符来访问 0-127 端口，例如 '\x54' 这个字符就会访问到 0x24 端口。输入： 得到类似这样的输入返回： 这就是刚开始第 0 页的二进制内容。并且通过如下的写入指令，来切换到第 i 页： 按顺序将所有可以读出来的页面都保存下来拼接起来就是源代码编译完以后的固件。查看题目逻辑，发现每修改一个轮子就会调用 rand 函数，将两边的轮子都改成这个函数的返回值，而这个函数就是通过一个全局的循环下标变量在

Documented artifact:
> i2c status: transaction completed / ready
02 00 06 02 04 0B 75 81 33 12 07 F4 E5 82 60 03
02 00 03 79 00 E9 44 00 60 1B 7A 00 90 09 54 78
81 75 A0 02 E4 93 F2 A3 08 B8 00 02 05 A0 D9 F4
DA F2 75 A0 FF E4 78 FF F6 D8 FD 78 00 E8 44 00

**Expected:** r \x54 64
...
w \x54 i

### analysis: 题解 (command 2)

本题基于 emu8051 的库搭建了一个 Intel 8051 的环境，固件的代码被加载运行，内容详见 firmware.c 。 8051 的编译工具 sdcc 非常容易获得，如果会使用的话可以极大简化本题分析的难度。在 ubuntu 下 sdcc 可以通过 apt 下载得到，其他发行版类似。 根据提示，0x24 端口里会有可以读写的内容，并且存储在 EEPROM 中。那么首先要绕过端口的数字检测来访问这个端口。在源代码中的 port_to_int8 函数中可以看到检测逻辑的漏洞：只检测了输入的端口数字长度是否为一个字符，但是没判断这个字符是不是数字。因此可以输入任意 ASCII 字符来访问 0-127 端口，例如 '\x54' 这个字符就会访问到 0x24 端口。输入： 得到类似这样的输入返回： 这就是刚开始第 0 页的二进制内容。并且通过如下的写入指令，来切换到第 i 页： 按顺序将所有可以读出来的页面都保存下来拼接起来就是源代码编译完以后的固件。查看题目逻辑，发现每修改一个轮子就会调用 rand 函数，将两边的轮子都改成这个函数的返回值，而这个函数就是通过一个全局的循环下标变量在

Documented artifact:
249 ;	firmware.c:27: init_rand&=7;
      0000BB 53 08 07         [24]  250 	anl	_init_rand,#0x07

**Expected:** r \x54 64
...
w \x54 i

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/《关于 RoboGame 的轮子永远调不准速度这件事》/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/《关于%20RoboGame%20的轮子永远调不准速度这件事》/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
