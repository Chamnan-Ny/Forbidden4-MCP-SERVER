# 2017SSCTF-Login

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82C93B9DBC28AF78`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2017SSCTF/Login-200/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2017SSCTF/Login-200/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017 SSCTF
**Difficulty:** 

## Description

Java层上了一堆中文变量。。。。。。 在一顿修复之后，大概的能梳理出校验过程 校验的地方 一层一层分析，这是一个native函数，需要使用IDA分析 使用IDA载入对应的so文件，有一个关键的encode()函数 跟入发现白茫茫一片 使用流程图查看，发现调用关系断开 先去掉下面这个块的函数尾 然后Force BL Call 即可修复，F5之后的代码也比较正常可读 伪代码 入口处看到了长度由12变为16位，也就是三位扩充成4位，猜测是Base64算法 找到一个转换表 使用WinHex找到对应偏移，C Source模式拷贝出来 IDA里没显示完全，其实应该是下面这样的 正常的Base64编码表如下 所以在这里写还原代码的时候不能使用下面这种常规编码表的方式 而是根据对应的char来查找index，然后拼接到一个int型数据里去，由于编码表是变形的，所以只能使用循环来查找 这里我放一份比较常规的Base64编码的C语言实现，可以跟反编译后的代码进行对比 Base64编码基于的一个原理就是6位01即可表示64个不同的字符在取第一个字符的时候，只需要取前6位，转为index，找到编码表对应的字符即可，但是这里的算法还进行了一次异或，所以最终的编码在计算的时候，需要把每4个字节的第一个字节跟0x3F进行异或，再去找对应的字符下标index 第二字节同样做了异或操作 第三和第四字节常规的编码，没有其余操作 结合输入的注册码为12位，那么我们还原的代码如下，对于后面的判断我就省略了 因为上一题的套路，我猜后面那个32位字符串就是应该用来解密的数据，所以直接拿来测试 输出 为了确定整个流程，再

## Concept

Java层上了一堆中文变量。。。。。。 在一顿修复之后，大概的能梳理出校验过程 校验的地方 一层一层分析，这是一个native函数，需要使用IDA分析 使用IDA载入对应的so文件，有一个关键的encode()函数 跟入发现白茫茫一片 使用流程图查看，发现调用关系断开 先去掉下面这个块的函数尾 然后Force BL Call 即可修复，F5之后的代码也比较正常可读 伪代码 入口处看到了长度由12变为16位，也就是三位扩充成4位，猜测是Base64算法 找到一个转换表 使用WinHex找到对应偏移，C Source模式拷贝出来 IDA里没显示完全，其实应该是下面这样的 正常的Base64编码表如下 所以在这里写还原代码的时候不能使用下面这种常规编码表的方式 而是根据对应的char来查找index，然后拼接到一个int型数据里去，由于编码表是变形的，所以只能使用循环来查找 这里我放一份比较常规的Base64编码的C语言实现，可以跟反编译后的代码进行对比 Base64编码基于的一个原理就是6位01即可表示64个不同的字符在取第一个字符的时候，只需要取前6位，转为index，找到编码表对应的字符即可，但是这里的算法还进行了一次异或，所以最终的编码在计算的时候，需要把每4个字节的第一个字节跟0x3F进行异或，再去找对应的字符下标index 第二字节同样做了异或操作 第三和第四字节常规的编码，没有其余操作 结合输入的注册码为12位，那么我们还原的代码如下，对于后面的判断我就省略了 因为上一题的套路，我猜后面那个32位字符串就是应该用来解密的数据，所以直接拿来测试 输出 为了确定整个流程，再

## Objective

Reproduce the documented solution for 2017SSCTF-Login and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 分析
- 0x01 分析 (command 2)
- 0x01 分析 (command 3)

## Phases

### analysis: 0x01 分析

Java层上了一堆中文变量。。。。。。 在一顿修复之后，大概的能梳理出校验过程 校验的地方 一层一层分析，这是一个native函数，需要使用IDA分析 使用IDA载入对应的so文件，有一个关键的encode()函数 跟入发现白茫茫一片 使用流程图查看，发现调用关系断开 先去掉下面这个块的函数尾 然后Force BL Call 即可修复，F5之后的代码也比较正常可读 伪代码 入口处看到了长度由12变为16位，也就是三位扩充成4位，猜测是Base64算法 找到一个转换表 使用WinHex找到对应偏移，C Source模式拷贝出来 IDA里没显示完全，其实应该是下面这样的 正常的Base64编码表如下 所以在这里写还原代码的时候不能使用下面这种常规编码表的方式 而是根据对应的char来查找index，然后拼接到一个int型数据里去，由于编码表是变形的，所以只能使用循环来查找 这里我放一份比较常规的Base64编码的C语言实现，可以跟反编译后的代码进行对比 Base64编码基于的一个原理就是6位01即可表示64个不同的字符在取第一个字符的时候，只需要取前6位，转为index，找到编码表对应的字

Documented artifact:
.text:000025CC ; START OF FUNCTION CHUNK FOR encode
.text:000025CC CODE16
.text:000025CC
.text:000025CC loc_25CC
.text:000025CC BX      PC
.text:000025CC ; END OF FUNCTION CHUNK FOR

**Expected:** JniTest.getValue(strInput.getBytes("utf-8"))
...
ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/
...
VVe1lD0ne^-^
...
DecryptUtils.checkRegCode(DecryptUtils.extensionTo32(JniTest.getValue(strInput.getBytes("utf-8"))), "01635e6c5f2378255f27356c11663165")
...
您查询的字符串是“cfcd208495d565ef66e7dff9f98764da”,解密的结果为“0”!

### analysis: 0x01 分析 (command 2)

Java层上了一堆中文变量。。。。。。 在一顿修复之后，大概的能梳理出校验过程 校验的地方 一层一层分析，这是一个native函数，需要使用IDA分析 使用IDA载入对应的so文件，有一个关键的encode()函数 跟入发现白茫茫一片 使用流程图查看，发现调用关系断开 先去掉下面这个块的函数尾 然后Force BL Call 即可修复，F5之后的代码也比较正常可读 伪代码 入口处看到了长度由12变为16位，也就是三位扩充成4位，猜测是Base64算法 找到一个转换表 使用WinHex找到对应偏移，C Source模式拷贝出来 IDA里没显示完全，其实应该是下面这样的 正常的Base64编码表如下 所以在这里写还原代码的时候不能使用下面这种常规编码表的方式 而是根据对应的char来查找index，然后拼接到一个int型数据里去，由于编码表是变形的，所以只能使用循环来查找 这里我放一份比较常规的Base64编码的C语言实现，可以跟反编译后的代码进行对比 Base64编码基于的一个原理就是6位01即可表示64个不同的字符在取第一个字符的时候，只需要取前6位，转为index，找到编码表对应的字

Documented artifact:
if ( v4 )
    dwDivideJudge = j_j___divsi3(_lenOfbaRegCode, 3) + 1;
else
    dwDivideJudge = j_j___divsi3(_lenOfbaRegCode, 3);// Java层注册码要求12位
lpStringBuffer = j_j_malloc(4 * dwDivideJudge);// 长度由12位扩充为16位

**Expected:** JniTest.getValue(strInput.getBytes("utf-8"))
...
ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/
...
VVe1lD0ne^-^
...
DecryptUtils.checkRegCode(DecryptUtils.extensionTo32(JniTest.getValue(strInput.getBytes("utf-8"))), "01635e6c5f2378255f27356c11663165")
...
您查询的字符串是“cfcd208495d565ef66e7dff9f98764da”,解密的结果为“0”!

### analysis: 0x01 分析 (command 3)

Java层上了一堆中文变量。。。。。。 在一顿修复之后，大概的能梳理出校验过程 校验的地方 一层一层分析，这是一个native函数，需要使用IDA分析 使用IDA载入对应的so文件，有一个关键的encode()函数 跟入发现白茫茫一片 使用流程图查看，发现调用关系断开 先去掉下面这个块的函数尾 然后Force BL Call 即可修复，F5之后的代码也比较正常可读 伪代码 入口处看到了长度由12变为16位，也就是三位扩充成4位，猜测是Base64算法 找到一个转换表 使用WinHex找到对应偏移，C Source模式拷贝出来 IDA里没显示完全，其实应该是下面这样的 正常的Base64编码表如下 所以在这里写还原代码的时候不能使用下面这种常规编码表的方式 而是根据对应的char来查找index，然后拼接到一个int型数据里去，由于编码表是变形的，所以只能使用循环来查找 这里我放一份比较常规的Base64编码的C语言实现，可以跟反编译后的代码进行对比 Base64编码基于的一个原理就是6位01即可表示64个不同的字符在取第一个字符的时候，只需要取前6位，转为index，找到编码表对应的字

Documented artifact:
unsigned char data[66] = {
    0x21, 0x3A, 0x23, 0x24, 0x25, 0x26, 0x28, 0x29, 0x2B, 0x2D, 0x2A, 0x2F, 0x60, 0x7E, 0x5F, 0x5B, 
    0x5D, 0x7B, 0x7D, 0x3F, 0x3C, 0x3E, 0x2C, 0x2E, 0x40, 0x5E, 0x61, 0x62, 0x63, 0x64, 0x65, 0x66, 
    0x67, 0x68, 0x69, 0x6A, 0x6B, 0x6C, 0x6D, 0x6E, 0x6F, 0x70, 0x71, 0x72, 0x73, 0x74, 0x75, 0x76, 
    0x77, 0x78, 0x79, 0x7A, 0x30, 0x31, 0x32, 0x33, 0x34, 0x35, 0x36, 0x37, 0x38, 0x39, 0x5C, 0x27, 
    0x3B, 0x00
};

**Expected:** JniTest.getValue(strInput.getBytes("utf-8"))
...
ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/
...
VVe1lD0ne^-^
...
DecryptUtils.checkRegCode(DecryptUtils.extensionTo32(JniTest.getValue(strInput.getBytes("utf-8"))), "01635e6c5f2378255f27356c11663165")
...
您查询的字符串是“cfcd208495d565ef66e7dff9f98764da”,解密的结果为“0”!

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2017SSCTF/Login-200/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2017SSCTF/Login-200/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
