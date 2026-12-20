# 1.6.1 密码学导论

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-201A1BB6A8729075`
> Repository: firmianay/CTF-All-In-One
> Original path: doc/1.6.1_crypto_intro.md
> Source: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.6.1_crypto_intro.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF All In One
**Difficulty:** 

## Description

掌握密码技术的基本思想 掌握密码体制的组成结构 熟悉置换、代替和代数等古典密码的编码方法 掌握密码体制的分类 掌握密码安全性的概念 了解密码在信息安全领域的实际应用

## Concept

掌握密码技术的基本思想 掌握密码体制的组成结构 熟悉置换、代替和代数等古典密码的编码方法 掌握密码体制的分类 掌握密码安全性的概念 了解密码在信息安全领域的实际应用

## Objective

Reproduce the documented solution for 1.6.1 密码学导论 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 小实验
- 1.4.2 简单替换密码
- 1.5.1 维吉尼亚密码

## Phases

### analysis: 小实验

破解一个凯撒密码 密文：GR BRXO LNHF UBSWRJUDSKB 凯撒秘密在线分析网站

**Expected:** https://planetcalc.com/1434/

### analysis: 1.4.2 简单替换密码

将明文中所使用的字母替换为另一套字母表，形成新的对应关系。这种替换可以是任意的一对一关系。 例如：现有一个简单替换密码表 简单替换密码很难通过穷举法来破译。 密钥空间：26！=26×25×24×⋯×3×2×1 破译简单替换密码 已知一段密文： 有用信息： 明文使用标准英文书写 使用简单替换密码 每个明文字母被唯一的密文字母替代 语言的每个字母都有其自身的特性，这是就像语言的指纹一样 最容易观察出的特性就是字母出现的频率 高频字母可以成为线索 低频字母可以成为线索 常见的字母组合可以成为线索（the , it , here , per 等） 密文越长越容易被破解 需要加入适当的猜测和推理 我们再次分析密文： 频率分析： 1. 猜测P Z可能是e和t； 2. 统计字母的相对频率-双字母 3. 猜测ZW可能是th，因此ZWP可能是the 4. 经过反复猜测、分析和处理，得到明文 it was disclosed yesterday that several informal but direct contacts have been made with political represent

**Expected:** 明文： crypto
密文： hzkrqb
...
UZQSOVUOHXMOPVGPOZPEVSGZWSZOPFPESXUDBMETSXAIZVUEPHZHMDZSHZOWSFPAPPDTSVPQUZWYMXUZUHSXEPYEPOPDZSZUFPOMBZWPFUPZHMDJUDTMOHMQ
...
UZQSOVUOHXMOPVGPOZPEVSGZWSZOPFPESXUDBMETSXAIZVUEPHZHMDZSHZOWSFPAPPDTSVPQUZWYMXUZUHSXEPYEPOPDZSZUFPOMBZWPFUPZHMDJUDTMOHMQ
...
https://quipqiup.com/

### analysis: 1.5.1 维吉尼亚密码

维吉尼亚密码（又译维热纳尔密码）是使用一系列凯撒密码组成密码字母表的加密算法，属于多表密码的一种简单形式。 维吉尼亚密码以其简单易用而著称，同时初学者通常难以破解，因而又被称为“不可破译的密码”。这也让很多人使用维吉尼亚密码来加密的目的就是为了将其破解。 维吉尼亚密码以布莱斯·德·维吉尼亚的名字来命名，然而其真正的发明者是莱昂·巴蒂斯塔·阿尔伯蒂。而维吉尼亚则发明过一种更强大的自动密钥密码。 为了生成密码，需要使用表格法。这一表格包括了26行字母表，每一行都由前一行向左偏移一位得到。具体使用哪一行字母表进行编译，是基于密钥进行的，在过程中会不断地变换。 明文：ATTACKATDAWN 密钥：LEMONLEMONLE 密文：LXFOPVEFRNHR 破译维吉尼亚密码 对于维吉尼亚密码，直接的频率分析却并不适用。 由于在维吉尼亚密码中，同一个字母可以被加密成不同的密文，因而简单的频率分析在这里并没有用。 如右图所示，任意截取了一段英文文章，加密后频率分布趋向平滑。 破译维吉尼亚密码的关键在于它的密钥是循环重复的。如果我们知道了密钥的长度，那密文就可以被看作是交织在一起的凯撒密码，而其中每一

**Expected:** https://planetcalc.com/2468/

## Source

- Repository: `firmianay/CTF-All-In-One`
- Path: `doc/1.6.1_crypto_intro.md`
- Commit: `a105064770f3454d168c2c5cf5c0763fb7d5f6e3`
- URL: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.6.1_crypto_intro.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
