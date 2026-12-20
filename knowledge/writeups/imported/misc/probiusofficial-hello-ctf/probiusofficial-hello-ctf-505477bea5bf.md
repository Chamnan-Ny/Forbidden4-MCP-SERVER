# Encode

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16E7C3220B13E4CB`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-crypto/Encode.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-crypto/Encode.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hello CTF
**Difficulty:** 

## Description

编码不同于密码，他的关键不是隐藏信息，而是处理信息，是信息的另一种表示形式，用于解决一些特殊字符、不可见字符的传输问题。 将原始信息变成编码信息的过程为 「编码 Encoding 」，反之，将编码信息转化回原始信息，转化的过程称之为 「解码 Decoding 」。 编码很少单独作为题目出现在CTF中，除开T0级别的签到题目，多数情况都贯穿CTF的各个方向，包括但不限于 杂项 和 密码学。

## Concept

编码不同于密码，他的关键不是隐藏信息，而是处理信息，是信息的另一种表示形式，用于解决一些特殊字符、不可见字符的传输问题。 将原始信息变成编码信息的过程为 「编码 Encoding 」，反之，将编码信息转化回原始信息，转化的过程称之为 「解码 Decoding 」。 编码很少单独作为题目出现在CTF中，除开T0级别的签到题目，多数情况都贯穿CTF的各个方向，包括但不限于 杂项 和 密码学。

## Objective

Reproduce the documented solution for Encode and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Hex
- Base家族
- Base家族 (command 2)
- 莫尔斯电码

## Tools

cyberchef

## Phases

### analysis: Hex

「Hex Hexadecimal 」 意为 "十六进制"，虽然十六进制经常用于与编码相关的上下文中，但它并不是一种编码，只是一种数值表示法。只不过在CTF中有时会以签到题目出现，比如： From Hex to String ,目前在赛题已经不再常见，而在此写出的目的也是为了提醒大家，良好的计算机基础，包括对各种进制的熟悉程度在CTF中也是相当重要。

**Expected:** 666c61677b5371756467792066657a2c20626c616e6b206a696d7020637277746820766f787d

### analysis: Base家族

Base家族的编码方式提供了一种方法，将原始的二进制数据转换成一个更“友好”的、由特定字符集组成的字符串格式，比如base64、base32、base16可以分别编码转化8位字节为6位、5位、4位。16,32,64分别表示用多少个字符来编码。 以Base64为例： 编码过程： 1. 将输入数据分割成长度为 3 的字节组。 2. 将这三个字节转换为4个6位的组。这样做是通过将这三个字节（总共24位）重组为4个6位的数值。 3. 使用这4个6位的数值作为索引，从BASE64字符集中选择对应的字符。 4. 如果输入数据的字节长度不是3的倍数，就在输出的BASE64字符串后面加上一个或两个'='字符作为填充。 1. 把 Base64 字符串去掉等号，转为二进制数 2. 从左到右，8 个位一组，多余位的扔掉，转为对应的 ASCII 码 其他Base编码过程同理，这里给出一些常见base的字符集和对应说明，读者可以自行尝试。

Documented artifact:
源文本：Go

G -> 01000111
o -> 01101111

得到8位binary：01000111 01101111

分组为6位binary：010001 110110 1111

补0：010001 110110 111100

对应十进制：17 54 60 (为数组下标)

ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/
-----------------↑------------------------------------↑-----↑---

010001 -> R
110110 -> 2
111100 -> 8

查表得：R28
补齐得：R28=

### analysis: Base家族 (command 2)

Base家族的编码方式提供了一种方法，将原始的二进制数据转换成一个更“友好”的、由特定字符集组成的字符串格式，比如base64、base32、base16可以分别编码转化8位字节为6位、5位、4位。16,32,64分别表示用多少个字符来编码。 以Base64为例： 编码过程： 1. 将输入数据分割成长度为 3 的字节组。 2. 将这三个字节转换为4个6位的组。这样做是通过将这三个字节（总共24位）重组为4个6位的数值。 3. 使用这4个6位的数值作为索引，从BASE64字符集中选择对应的字符。 4. 如果输入数据的字节长度不是3的倍数，就在输出的BASE64字符串后面加上一个或两个'='字符作为填充。 1. 把 Base64 字符串去掉等号，转为二进制数 2. 从左到右，8 个位一组，多余位的扔掉，转为对应的 ASCII 码 其他Base编码过程同理，这里给出一些常见base的字符集和对应说明，读者可以自行尝试。

Documented artifact:
密文： R28=
去掉=：R28
对应十进制（ASCII 码）：    17     54     60 
还原位6位二进制 ：       010001 110110 111100
重新分组为8位二进制：     01000111 01101111 00
8位二进制转换为对应ASCII码：  G        o     /(丢弃不完整部分)
得到原文：Go

### analysis: 莫尔斯电码

「 摩尔斯电码 Morse code 」也被称作摩斯密码，当然虽然有密码一词，但其并不属于加解密算法，而是一种经典的编码方式。 下面是一个示例： 原文 Squdgy fez, blank jimp crwth vox 编码后 ... --.- ..- -.. --. -.--:..-. . --.. --..--:-... .-.. .- -. -.-:.--- .. -- .--.:-.-. .-. .-- - ....:...- --- -..-

Documented artifact:
A  .-    N  -.    .  .-.-.-  +  .-.-.    1  .----
B  -...  O  ---   ,  --..--  _  ..--.-   2  ..---
C  -.-.  P  .--.  :  ---...  $  ...-..-  3  ...--
D  -..   Q  --.-  "  .-..-.  &  .-...    4  ....-
E  .     R  .-.   '  .----.  /  -..-.    5  .....
F  ..-.  S  ...   !  -.-.--              6  -....
G  --.   T  -     ?  ..--..              7  --...
H  ....  U  ..-   @  .--.-.              8  ---..
I  ..    V  ...-  -  -....-              9  ----.
J  .---  W  .--   ;  -.-.-.              0  -----
K  -.-   X  -..-  (  -.--.           
L  .-..  Y  -.--  )  -.--.-          
M  --    Z  --..  =  -...-

### analysis: 敲击码

「 敲击码 Tap code 」是一种以非常简单的方式对文本信息进行编码的方法。因该编码对信息通过使用一系列的点击声音来编码而命名. 敲击码是基于5×5 方格 波利比奥斯方阵 来实现的，不同点是用K字母被整合到C中。 敲击码表:

Documented artifact:
1  2  3  4  5
1 A  B C/K D  E
2 F  G  H  I  J
3 L  M  N  O  P
4 Q  R  S  T  U
5 V  W  X  Y  Z

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-crypto/Encode.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-crypto/Encode.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
