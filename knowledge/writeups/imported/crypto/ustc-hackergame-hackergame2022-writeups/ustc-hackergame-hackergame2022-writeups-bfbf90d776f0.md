# 不可加密的异世界

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2710C36616387846`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/不可加密的异世界/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/不可加密的异世界/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：math 题目分值：疏忽的神（200）+ 心软的神（200）+ 严苛的神（250） 某节密码学导论课上，老师枯燥地讲着对称加密算法，而地心引力正诱惑着你上眼皮疯狂下坠，眼前的世界朦朦胧胧地在晃动的时候，你心想，要是这个世界没有加密算法该多好，什么 Feistel 结构、置乱、非线性运算通通不需要，万恶的加密掩盖了这世界的真实……终于你两眼一耷拉，进入了梦乡。 “旅行者，欢迎来到 Plain World！” 当你恍然苏醒过来，耳边传来了这一句话。看着周遭完全陌生的环境，你意识到自己好像穿越了。 “没错，某位神灵听见了你的心声，于是将你从混浊、满是秘密与猜忌的加密世界里转生到了无密的纯净世界，在这里，只有能让加密算法全部失效的智者才能得到最终的归宿，否则你将永远迷失。” “在这里，你将接受三位神明的考验。” 虽然满脑子是问号，你还是跟随着这个声音的指引进入了这个不可加密的世界……

## Concept

题目分类：math 题目分值：疏忽的神（200）+ 心软的神（200）+ 严苛的神（250） 某节密码学导论课上，老师枯燥地讲着对称加密算法，而地心引力正诱惑着你上眼皮疯狂下坠，眼前的世界朦朦胧胧地在晃动的时候，你心想，要是这个世界没有加密算法该多好，什么 Feistel 结构、置乱、非线性运算通通不需要，万恶的加密掩盖了这世界的真实……终于你两眼一耷拉，进入了梦乡。 “旅行者，欢迎来到 Plain World！” 当你恍然苏醒过来，耳边传来了这一句话。看着周遭完全陌生的环境，你意识到自己好像穿越了。 “没错，某位神灵听见了你的心声，于是将你从混浊、满是秘密与猜忌的加密世界里转生到了无密的纯净世界，在这里，只有能让加密算法全部失效的智者才能得到最终的归宿，否则你将永远迷失。” “在这里，你将接受三位神明的考验。” 虽然满脑子是问号，你还是跟随着这个声音的指引进入了这个不可加密的世界……

## Objective

Reproduce the documented solution for 不可加密的异世界 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CBC 模式指定任意密文分组
- CBC 模式指定任意密文分组 (command 2)

## Tools

netcat, python, pycryptodome, sage

## Phases

### analysis: CBC 模式指定任意密文分组

CBC 模式的字节反转攻击算是 CTF 中老生常谈的考点了，这里也是稍微利用了一下 CBC 的模式特征： 如果在 CBC 分组加密模式下，我们可以选择 IV 并且已知 Key 的值的话，那么 IV 这 16 个字节的冗余可以转移到任意一个密文分组：也就是说我们可以任意指定一个密文分组的值，从而反推出所有密文分组的值以及 IV 的值。特别地，当明文长度就是一个分组时，我们可以控制整个密文的值。原理如下，假设我们指定密文分组 $C_i$ 为原来的明文 $m_i$： $C_{i}$ 之后的密文：按 CBC 模式加密即可，初始 IV 就是 $C_i$，密钥为 Key（这部分按标准 CBC 加密即可）。 $C_{i}$ 之前的密文： $C_{i-1} = Dec(C_i) \oplus M_i$，以此类推，直到 IV 的值确定。 第一问根据提示，我们只要控制明文长度不超过 16 字节即可，因此随便输入单个字母，然后往前面推一步，就得到了 IV 值，第二问就是第一问的一个拓展，我们每次指定一个分组加密后为明文即可，主要的攻击代码写出来如下： from Crypto.Util.number impo

Documented artifact:
## 逆 CRC128 哈希

Hacker Game 之前也出过 `crc128` 类似的题：[2020 年的题目「中间人」](https://github.com/USTC-Hackergame/hackergame2020-writeups/tree/master/official/%E4%B8%AD%E9%97%B4%E4%BA%BA)，更进一步可以找到 TCTF 的这道题：[fixed point](https://hxp.io/blog/51/0CTF-Quals-2019-fixed-point-writeup/)。无一例外，它们都利用了 crc128 的仿射函数性质：Affine Function in $GF(2^{128})$，其中 TCTF 这题的 writeup 还介绍了基于多项式的 crc 的表示方式，这个方式也可以直接求逆，这里介绍另外一种用矩阵的方式写出 crc 的表达式。crc 仿射函数最容易验证的性质就是： $crc(\Delta \oplus a)\oplus crc(\Delta \oplus  b) = \<REDACTED_FLAG>\quad  \forall \Delta$。也就是说只要两个明文的差分是一样的，那么它们 crc 哈希后的差分就是一个固定值。这个固定值是可以写出来的，定义 $\\_crc(x) = crc(x) \oplus crc(0^l)$，其中 $0^l$ 代表与 x 等长的 `"\x00"` 字节流。对于任意**等长的输入**就有:  

$$
\\_crc(\Delta \oplus a)\oplus \\_crc(\Delta \oplus  b) = \\_crc(a \oplus b)
$$

$$
\<REDACTED_FLAG>
\<REDACTED_FLAG> \implies \forall x_i, n \quad \oplus_1^n \\_crc(x_i) =  \\_crc(\oplus_1^n x_i)
\<REDACTED_FLAG>
$$

其中 $\oplus$ 等价于 $GF(2)^{k}(\forall k \in Z)$ 上的加法，所以上式在 $GF(2)$ 上可记为：

$$
\forall x_i \in GF(

**Expected:** return iv,aes_cbc.

### analysis: CBC 模式指定任意密文分组 (command 2)

CBC 模式的字节反转攻击算是 CTF 中老生常谈的考点了，这里也是稍微利用了一下 CBC 的模式特征： 如果在 CBC 分组加密模式下，我们可以选择 IV 并且已知 Key 的值的话，那么 IV 这 16 个字节的冗余可以转移到任意一个密文分组：也就是说我们可以任意指定一个密文分组的值，从而反推出所有密文分组的值以及 IV 的值。特别地，当明文长度就是一个分组时，我们可以控制整个密文的值。原理如下，假设我们指定密文分组 $C_i$ 为原来的明文 $m_i$： $C_{i}$ 之后的密文：按 CBC 模式加密即可，初始 IV 就是 $C_i$，密钥为 Key（这部分按标准 CBC 加密即可）。 $C_{i}$ 之前的密文： $C_{i-1} = Dec(C_i) \oplus M_i$，以此类推，直到 IV 的值确定。 第一问根据提示，我们只要控制明文长度不超过 16 字节即可，因此随便输入单个字母，然后往前面推一步，就得到了 IV 值，第二问就是第一问的一个拓展，我们每次指定一个分组加密后为明文即可，主要的攻击代码写出来如下： from Crypto.Util.number impo

**Expected:** return iv,aes_cbc.

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/不可加密的异世界/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/不可加密的异世界/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
