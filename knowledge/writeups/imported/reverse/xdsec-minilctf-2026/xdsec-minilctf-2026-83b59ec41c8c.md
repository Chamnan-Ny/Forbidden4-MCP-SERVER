# Vectorized Mirage: Revenge Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D12F625E299C24E2`
> Repository: XDSEC/miniLCTF_2026
> Original path: OfficialWriteups/reverse/VectorizedMirage-revenge/VectorizedMirage-revenge.md
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/reverse/VectorizedMirage-revenge/VectorizedMirage-revenge.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

注：本题题解参考2024强网杯 https://blog.hxzzz.asia/archives/311/ ez_vm 这题的核心是一个被虚拟化保护包裹的 VM checker。选手拿到的只有发布版二进制，VIRTUALIZER_START 到 VIRTUALIZER_END 之间的内容一律视为不可见黑盒（CodeVirtualizer商业化虚拟机）。题目预期解也建立在这个假设上： 1. 不去尝试读出 VM dispatcher 的虚拟化实现。 2. 利用未虚拟化的 handler 边界进行 hook 和运行时观测。 3. 从运行时调用参数和内存中的白盒表恢复出等价的白盒 AES-256 网络。 4. 通过 DFA 恢复轮密钥，最终回推出明文 flag。 最终 flag：

## Concept

注：本题题解参考2024强网杯 https://blog.hxzzz.asia/archives/311/ ez_vm 这题的核心是一个被虚拟化保护包裹的 VM checker。选手拿到的只有发布版二进制，VIRTUALIZER_START 到 VIRTUALIZER_END 之间的内容一律视为不可见黑盒（CodeVirtualizer商业化虚拟机）。题目预期解也建立在这个假设上： 1. 不去尝试读出 VM dispatcher 的虚拟化实现。 2. 利用未虚拟化的 handler 边界进行 hook 和运行时观测。 3. 从运行时调用参数和内存中的白盒表恢复出等价的白盒 AES-256 网络。 4. 通过 DFA 恢复轮密钥，最终回推出明文 flag。 最终 flag：

## Objective

Reproduce the documented solution for Vectorized Mirage: Revenge Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目概述
- 一、黑盒视角下先做什么
- 2.2 VM 程序结构
- 三、最终比较先逆掉

## Phases

### analysis: 题目概述

注：本题题解参考2024强网杯 https://blog.hxzzz.asia/archives/311/ ez_vm 这题的核心是一个被虚拟化保护包裹的 VM checker。选手拿到的只有发布版二进制，VIRTUALIZER_START 到 VIRTUALIZER_END 之间的内容一律视为不可见黑盒（CodeVirtualizer商业化虚拟机）。题目预期解也建立在这个假设上： 1. 不去尝试读出 VM dispatcher 的虚拟化实现。 2. 利用未虚拟化的 handler 边界进行 hook 和运行时观测。 3. 从运行时调用参数和内存中的白盒表恢复出等价的白盒 AES-256 网络。 4. 通过 DFA 恢复轮密钥，最终回推出明文 flag。 最终 flag：

**Expected:** <REDACTED_FLAG>

### analysis: 一、黑盒视角下先做什么

发布版程序行为非常简单： 输入长度要求是 16 字节，或者 miniL{...} 格式中花括号里的 16 字节。 在黑盒前提下，第一步目标只有两个： 1. 证明程序内部对 16 字节块做了确定性的分组变换。 2. 找出哪些位置依然可观察、可插桩。

**Expected:** flag> ...
accepted / rejected

### analysis: 2.2 VM 程序结构

把一次成功运行中的 handler 序列记录下来后，很容易发现每轮结构高度重复： 1. 对每一列的 4 个输出字节分别累积 4 项贡献。 2. 每个输出字节都是 4 次 WB_MID 结果异或起来。 3. 暂存到 scratch。 4. 再整体搬回 state。 这是非常典型的白盒 AES 列混合形态： 到这里已经可以合理怀疑这是白盒 AES，而不是自定义分组算法。

**Expected:** 单字节查表 -> 四项异或合并 -> 形成新一列

### analysis: 三、最终比较先逆掉

在黑盒题里，优先把最终比较逆出来，因为这一步最稳定，也能立刻给出目标密文。 最终比较不是直接和常量逐字节比较，而是做了一个置换加掩码： 把它逆回去就得到白盒 AES 的目标输出块： 也就是： 后面所有工作都变成：

```c
index = (i * 5 + 3) & 15
mask  = rotl8(0x71 + 0x33 * i, i & 7)
diff |= (output[index] ^ mask) ^ blob[i]
```

**Expected:** 37 9c 79 a0 c4 f1 55 69 75 b5 41 8f ce ab 88 fa
...
379c79a0c4f1556975b5418fceab88fa
...
求一个 16 字节明文 P，使得 白盒AES(P) = 379c79a0c4f1556975b5418fceab88fa

### analysis: 4.1 `kInit` 的含义

对每个位置 i，kInit[i] 都是一个 256 项字节置换表，形态可以直接拟合成： 也就是初始 AddRoundKey。 从表中直接取 kInit[i][0] 就能拿到第 0 轮轮密钥字节： 这一步非常重要，因为它说明白盒没有做更深的输入编码，初始层只是单纯异或轮密钥。

**Expected:** kInit[i][x] = x ^ a0[i]
...
05 93 0f 0d af dd dd 5a dc 15 3f c0 4e 22 57 1d

### analysis: 4.2 `kFinal` 的含义

对每个 kFinal[out_idx]，都能唯一拟合为： 这就是末轮标准结构： 注意这里有一个输出字节编码 b[out_idx]，它解释了为什么直接把表当成标准 AES 的末轮时会看到额外偏移。

**Expected:** kFinal[out_idx][x] = Sbox[x ^ a[out_idx]] ^ b[out_idx]
...
AddRoundKey -> SubBytes -> output encoding

### analysis: 4.3 `kMid` 的含义

中间轮表最关键。把每个 kMid[round][column][source_row][output_row] 拿出来拟合，都会唯一落到下面的形式： 其中： 1. MC 是 AES 的 MixColumns 系数矩阵 2. a_r[src] 是该源字节对应的轮密钥掩码 3. b_r[...] 是白盒输出编码带来的常量项 AES 的 MixColumns 系数矩阵正好对应观测结果： 每个输出字节会把 4 个这样的单字节贡献异或起来，所以同一列的 4 个 b_r[...] 也会一起异或成一个列常量。 到这里，白盒表的真实结构已经完全落地： 这就是标准白盒 AES。

**Expected:** kMid[r][c][sr][or][x] = MC[or][sr] * Sbox[x ^ a_r[src]] ^ b_r[c,or,sr]
...
2 3 1 1
1 2 3 1
1 1 2 3
3 1 1 2
...
中间轮 = ShiftRows 后的单字节 Sbox 查表 + MixColumns 线性组合 + 输出编码常量

### analysis: 5.1 推荐 hook 点

最省事的是直接 hook 这三个 handler： 1. h_wb_init(vm) 2. h_wb_mid(vm) 3. h_wb_final(vm) 记录字段建议如下： 当你给 256 个不同输入跑足够多次，或者直接在 handler 内部遍历 0..255 测试输入，就能把整张白盒表导出来。

**Expected:** handler 类型
立即数参数
输入字节 value
输出字节 result
轮号 / 列号 / source_row / output_row

### analysis: 5.2 题目里的 DFA 入口

题目预期思路里，选手在拿到等价白盒表以后，下一步是做故障注入。最自然的 fault 点有两个： 1. 某一轮 WB_MID 的输出写回 scratch 之前 2. 最后一轮前的 state 某个字节 对 AES 而言，倒数第二轮列上的单字节故障会在末轮输出形成 4 字节差分。这正是经典 DFA 场景： 这里的 e 是某个 GF(2^8) 上的故障值。 因为我们已经通过 hook 把末轮的输出编码 b[out_idx] 拟合掉了，所以 DFA 直接可以在“解码后的标准 AES 末轮输出”上进行。这样恢复的是末轮轮密钥 K14。

**Expected:** 2e,1e,1e,3e
1e,2e,3e,1e
1e,3e,2e,1e
3e,1e,1e,2e

### analysis: 6.1 先解码目标输出

最终比较逆出来的目标块是：

**Expected:** C = 379c79a0c4f1556975b5418fceab88fa

### analysis: 6.2 逆掉 `kFinal`

对每个输出字节： 这里 src 和 out 的对应关系来自末轮的 ShiftRows 布局：

**Expected:** state_before_final[src] = InvSbox(C[out] ^ b[out]) ^ a_final[src]
...
src = ((column + row) & 3) * 4 + row
out = column * 4 + row

### analysis: 6.3 逆 13 个中间轮

对每个中间轮，按下面三步逆回去： 1. 先把每个输出字节异或掉聚合常量 d_r[out] 2. 对每一列做 InvMixColumns 3. 对每个源字节做 InvSbox 并异或掉该轮字节掩码 a_r[src] 公式写成：

**Expected:** W[out] = state[out] ^ d_r[out]
Z[col] = InvMixColumns(W[col])
prev[src] = InvSbox(Z[src]) ^ a_r[src]

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `OfficialWriteups/reverse/VectorizedMirage-revenge/VectorizedMirage-revenge.md`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/reverse/VectorizedMirage-revenge/VectorizedMirage-revenge.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
