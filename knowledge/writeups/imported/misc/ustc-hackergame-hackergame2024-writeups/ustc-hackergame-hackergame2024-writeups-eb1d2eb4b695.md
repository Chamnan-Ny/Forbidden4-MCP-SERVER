# 神秘代码 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CCD9AEFBB3B03D16`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/神秘代码 2/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/神秘代码%202/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：你好，_（三个字母）（100）+ 多想想，再看看（250）+ 阴影之下（350） 出题人 R 是套娃 Misc（杂项）爱好者。据说，他在战队招新时出了一道有一千层套娃的 Misc 题目，包括但不限于： 凯撒密码 Base64 编码 RFC 1751 Zstandard xz bzip2 zlib 最后以一个 Base64 编码大火收汁儿，名曰「神秘代码」。结果不出所料，这道题被其他所有人都骂惨了。 「这次 Hackergame 你不许出神秘代码了！」 出题人 R 想了想，以他的理解出了这道题目，毕竟没有人说不能出神秘代码 2 嘛！而且，既然是神秘代码 2，那我有两个「神秘代码」，不过分吧？ 提示： 1. 这是一道逆向题目 2. 每一道题目会输出两行，第一行是 Base64 编码的字节码，第二行是代码运行结果 3. 代码的输入是 flag 经过 zlib 压缩后的结果，这次真的只有两层，不做千层饼了 4. 你可能是百度搜索的受害者 5. 我已经绞尽脑汁给你们提示了饶了我吧 你可以通过 nc {target_ip} 32100 来连接，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

## Concept

题目分类：binary 题目分值：你好，_（三个字母）（100）+ 多想想，再看看（250）+ 阴影之下（350） 出题人 R 是套娃 Misc（杂项）爱好者。据说，他在战队招新时出了一道有一千层套娃的 Misc 题目，包括但不限于： 凯撒密码 Base64 编码 RFC 1751 Zstandard xz bzip2 zlib 最后以一个 Base64 编码大火收汁儿，名曰「神秘代码」。结果不出所料，这道题被其他所有人都骂惨了。 「这次 Hackergame 你不许出神秘代码了！」 出题人 R 想了想，以他的理解出了这道题目，毕竟没有人说不能出神秘代码 2 嘛！而且，既然是神秘代码 2，那我有两个「神秘代码」，不过分吧？ 提示： 1. 这是一道逆向题目 2. 每一道题目会输出两行，第一行是 Base64 编码的字节码，第二行是代码运行结果 3. 代码的输入是 flag 经过 zlib 压缩后的结果，这次真的只有两层，不做千层饼了 4. 你可能是百度搜索的受害者 5. 我已经绞尽脑汁给你们提示了饶了我吧 你可以通过 nc {target_ip} 32100 来连接，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

## Objective

Reproduce the documented solution for 神秘代码 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 第一题
- 第一题 (command 2)
- 第二题
- 第三题

## Tools

netcat, cyberchef, git

## Phases

### analysis: 第一题

参考题面中 第一行是 Base64 编码的字节码 ，反编码出字节码： 发现字节码后面有一段明文，是打乱的 Base64 字符表。 猜测是换表 Base64，使用你能想到的任何工具进行解码，这里使用 CyberChef 作为参考。

Documented artifact:
oAEHgBA3AIAXFoAECCAASIASFmAAAQCAARABASYfgAAQHYAABKABgjgUgBgXBAeABgQZgEAfH4A/HAQGgAYJIAAPAoAABKABgjgUgBgXoAAAgAERgAARbIABEAYgAANAABqAAIAAEKABgjgUgBgXoD0YFwEBBoAGCSD/86ABDxcCAFRCQzhvdGRKMlZhNlJLRHNXY2xTcVp2MFE1Zk1oUFlpM0hlTHVtL0FPakVyaytwekZVbkk0Tnk5N3dYR2cxeGI=
YVFrluNRqlLVnCUvnCg+qq3kZA8KlgbV6RGWBWoGHMlhUsSEl2slxsSlND6eNVS72ks48JKts7snxBULuXagxKaasoZtU0eItBR6OISSUtcSW7+f63qMuD7eJoQ8TayuVMT=

### analysis: 第一题 (command 2)

参考题面中 第一行是 Base64 编码的字节码 ，反编码出字节码： 发现字节码后面有一段明文，是打乱的 Base64 字符表。 猜测是换表 Base64，使用你能想到的任何工具进行解码，这里使用 CyberChef 作为参考。

Documented artifact:
b'\xa0\x01\x07\x80\x107\x00\x80\x17\x16\x80\x04\x08 \x00H\x80\x12\x16`\x00\x01\x00\x80\x01\x10\x01\x01&\x1f\x80\x00\x10\x1d\x80\x00\x04\xa0\x01\x828\x14\x80\x18\x17\x04\x07\x80\x06\x04\x19\x80@\x1f\x1f\x80?\x1c\x04\x06\x80\x06\t \x00\x0f\x02\x80\x00\x04\xa0\x01\x828\x14\x80\x18\x17\xa0\x00\x00\x80\x01\x11\x80\x00\x11l\x80\x01\x10\x06 \x00\x03@\x00\x1a\x80\x00\x80\x00\x10\xa0\x01\x828\x14\x80\x18\x17\xa0=\x18\x17\x01\x01\x06\x80\x06\t \xff\xf3\xa0\x01\x0f\x17\x02\x00TBC8otdJ2Va6RKDsWclSqZv0Q5fMhPYi3HeLum/AOjErk+pzFUnI4Ny97wXGg1xb'

### analysis: 第二题

根据第一题的提示： 第二题开始，需要对 uxn/tal 有基本了解。 第二题的代码没有经过混淆，但是作为汇编字节码，逆向天然有一定困难。 uxntal 的指令集：uxntal opcodes uxntal 的设备：varvara uxn 的逆向工具为 uxndis，不过作为自产自销的工具，需要先配置 uxn 环境。 以下为反汇编核心内容（最下面那 64 byte 就别看了，一看就知道不是 code）： 可以简单的切分 BRK, JMP2r 作为向量/函数结尾

Documented artifact:
@on-reset ( -> | manually added )
0100:   80 3f      LIT 3f
0102:   80 01      LIT 01
( 3f 01 | 我一开始还以为会是一个 LIT2 但是貌似 uxnlin 会报但是 uxnasm 不会优化 )
0104:   11         STZ ( 将 3f 放置在 0001 )
0105:   a0 01 0c   LIT2 010c ( 010c 看着不像下面那玩意吗? 向量的地址 )
0108:   80 10      LIT 10
010a:   37         DEO2 ( 将 010c 放入 Console/vector(10) 中, 参见varvara )
010b:   00         BRK ( 睡了 )

@on-console ( -> | manually added )
010c:   80 17      LIT 17  ( 17: Console/type )   

@core ( byte -- | manually added )
011c:   80 01      LIT 01
011e:   10         LDZ ( 读内存 0001 的一个 byte, 由上面代码知道其初始值为 3f, 接下来将这个 byte 称作 bitmask )
( byte bitmask )
011f:   26         DU

### analysis: 第三题

对于第三题没做出来的人的提示：第三题运行时有参数，如果因为这个卡住可以再去看看 第三题中包含了一些简单的混淆，混淆原理相当简单...... 只是加了一点不会被使用的代码以及没有删除的调试代码罢了，逆向过程基本和上一题一致，这里简单带过。 这一题最后的字母表是没有用的，是调试代码的一部分，顺便欺骗一下不愿意认真逆向的选手（都到这一步了，其实没有人会上当吧？） 程序的过程是：3 byte -> 24 bits -> 6 + 6 + 6 + 6 bits -> (2 + 4) bits -> viginere cipher -> 输出。 Viginere 密码的密钥由参数给出。 为了使这题变得可做，Viginere 密码的密钥长度必定为奇数。 因为经过 zip 产生的 4 组数据大小为 0-64，经过 putchar & hexify 过程后变为 3-6 0-15 两个数，因此可以反过来限制 Viginere 密钥的可能性，枚举并且进行解压可以得到 flag。 三道题的 exp 与 rom 文件对应的源代码可以参考对应文件夹下的代码。

Documented artifact:
@on-reset ( -> )
0100:   a0 01 13   LIT2 0113 ( @on-argument )
0103:   80 10      LIT 10    ( .Console/vector )
0105:   37         DEO2
0106:   80 17      LIT 17    ( .Console/type )
0108:   16         DEI
0109:   20 00 06   JCI +6    ( no-queue(0)? jump to BRK )
010c:   a0 01 2f   LIT2 012f ( @on-stdin )
010f:   80 10      LIT 10    ( .Console/vector )
0111:   37         DEO2
0112:   00         BRK

@on-argument ( -> )
0113:   80 17      LIT 17    ( .Console/type )
0115:   16         DEI
0116:   80 04      LIT 04    ( argument-end(4) )
0118:   09         NEQ
0119:   20 00 07   JCI +7    ( to 0123 )
011c:   a0 01 2f   LIT2 012f ( @on-stdin )
011f:   80 10      LIT 10    ( .Console/vector )
0121:   37         DEO2
0122:   00         BRK
0123:   80 12      LIT 12    ( .Console/read )
0125:   16         DEI
0126:   80 ff      LIT ff    ( counter value, use program bytes as cache )
0128:   01         INC
( byte newcounter )
0129:   80 fb      LIT fb    ( relative to 0127 )
012b:   93         STR

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/神秘代码 2/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/神秘代码%202/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
