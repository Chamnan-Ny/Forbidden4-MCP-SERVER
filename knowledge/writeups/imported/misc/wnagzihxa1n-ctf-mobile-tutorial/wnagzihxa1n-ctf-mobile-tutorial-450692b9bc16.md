# 20150CTF-simple

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8DC257A50A8D7B79`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 20150CTF/simple-150/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/20150CTF/simple-150/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 20150 CTF
**Difficulty:** 

## Description

Java层简单明了的写了从res/raw文件夹读取flag.txt，然后输入数据进行对比 对着目录找到flag.txt Flag：<REDACTED_FLAG> 仿佛是在嘲笑我 抱着打死不信出题人半个字的原则，输入APP验证，然而Wrong 发现有一个so文件 IDA打开，发现有.init_array段，调用了my_init() 看着这命名，目测是签名验证反调试，然后有一个hook操作 回想在Java层输入的Flag不正确，再结合这里，应该就是有坑，这个坑目测就是hook了某个函数 再从传入的参数来看，应该是read() 于是就翻啊翻，找啊找，找到一个小朋友...... 通常在自定义的函数里有异或操作往往说明这里是一个关键 注意前面有一个v5，其中的两个参数用在了后面的异或操作中，v3可能是某数组的起始地址，v10可能是长度 再进一步猜测，它是read()想到这里，我们把dest[]数组从so里拷贝出来 这里有个小技巧，可以使用Winhex的拷贝功能，找到偏移后，右键用C Source 写个简单的脚本异或一下 输出 到这里可以确定我们的猜测，so里hook了read()函数，我们输入的字符串被异或后再和flag.txt里的数据对比

## Concept

Java层简单明了的写了从res/raw文件夹读取flag.txt，然后输入数据进行对比 对着目录找到flag.txt Flag：<REDACTED_FLAG> 仿佛是在嘲笑我 抱着打死不信出题人半个字的原则，输入APP验证，然而Wrong 发现有一个so文件 IDA打开，发现有.init_array段，调用了my_init() 看着这命名，目测是签名验证反调试，然后有一个hook操作 回想在Java层输入的Flag不正确，再结合这里，应该就是有坑，这个坑目测就是hook了某个函数 再从传入的参数来看，应该是read() 于是就翻啊翻，找啊找，找到一个小朋友...... 通常在自定义的函数里有异或操作往往说明这里是一个关键 注意前面有一个v5，其中的两个参数用在了后面的异或操作中，v3可能是某数组的起始地址，v10可能是长度 再进一步猜测，它是read()想到这里，我们把dest[]数组从so里拷贝出来 这里有个小技巧，可以使用Winhex的拷贝功能，找到偏移后，右键用C Source 写个简单的脚本异或一下 输出 到这里可以确定我们的猜测，so里hook了read()函数，我们输入的字符串被异或后再和flag.txt里的数据对比

## Objective

Reproduce the documented solution for 20150CTF-simple and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 分析
- 0x01 分析 (command 2)
- 0x01 分析 (command 3)

## Phases

### analysis: 0x01 分析

Java层简单明了的写了从res/raw文件夹读取flag.txt，然后输入数据进行对比 对着目录找到flag.txt Flag：<REDACTED_FLAG> 仿佛是在嘲笑我 抱着打死不信出题人半个字的原则，输入APP验证，然而Wrong 发现有一个so文件 IDA打开，发现有.init_array段，调用了my_init() 看着这命名，目测是签名验证反调试，然后有一个hook操作 回想在Java层输入的Flag不正确，再结合这里，应该就是有坑，这个坑目测就是hook了某个函数 再从传入的参数来看，应该是read() 于是就翻啊翻，找啊找，找到一个小朋友...... 通常在自定义的函数里有异或操作往往说明这里是一个关键 注意前面有一个v5，其中的两个参数用在了后面的异或操作中，v3可能是某数组的起始地址，v10可能是长度 再进一步猜测，它是read()想到这里，我们把dest[]数组从so里拷贝出来 这里有个小技巧，可以使用Winhex的拷贝功能，找到偏移后，右键用C Source 写个简单的脚本异或一下 输出 到这里可以确定我们的猜测，so

Documented artifact:
__int64 my_init()
{
    int PID; // r0@3
    __int64 v1; // ST00_8@3

    j_j_set_logfunction(nullsub_2);
    if ( CheckSig() )
        j_j_exit(0);
    PID = j_j_getpid();
    j_j_hook(&unk_6004, PID, "libc.", "read", CheckStrace, CheckPtrace, 0);
    return v1;
}

### analysis: 0x01 分析 (command 2)

Java层简单明了的写了从res/raw文件夹读取flag.txt，然后输入数据进行对比 对着目录找到flag.txt Flag：<REDACTED_FLAG> 仿佛是在嘲笑我 抱着打死不信出题人半个字的原则，输入APP验证，然而Wrong 发现有一个so文件 IDA打开，发现有.init_array段，调用了my_init() 看着这命名，目测是签名验证反调试，然后有一个hook操作 回想在Java层输入的Flag不正确，再结合这里，应该就是有坑，这个坑目测就是hook了某个函数 再从传入的参数来看，应该是read() 于是就翻啊翻，找啊找，找到一个小朋友...... 通常在自定义的函数里有异或操作往往说明这里是一个关键 注意前面有一个v5，其中的两个参数用在了后面的异或操作中，v3可能是某数组的起始地址，v10可能是长度 再进一步猜测，它是read()想到这里，我们把dest[]数组从so里拷贝出来 这里有个小技巧，可以使用Winhex的拷贝功能，找到偏移后，右键用C Source 写个简单的脚本异或一下 输出 到这里可以确定我们的猜测，so

Documented artifact:
unsigned AnsiChar data[35] = {
	0x00, 0x00, 0x00, 0x00, 0x00, 0x1D, 0x1B, 0x48, 0x2C, 0x0C, 0x24, 0x02, 0x02, 0x09, 0x3A, 0x0B, 
	0x3B, 0x0E, 0x03, 0x3A, 0x39, 0x0C, 0x08, 0x11, 0x00, 0x00, 0x1A, 0x09, 0x0C, 0x29, 0x20, 0x58, 
	0x44, 0x00, 0x00
};

### analysis: 0x01 分析 (command 3)

Java层简单明了的写了从res/raw文件夹读取flag.txt，然后输入数据进行对比 对着目录找到flag.txt Flag：<REDACTED_FLAG> 仿佛是在嘲笑我 抱着打死不信出题人半个字的原则，输入APP验证，然而Wrong 发现有一个so文件 IDA打开，发现有.init_array段，调用了my_init() 看着这命名，目测是签名验证反调试，然后有一个hook操作 回想在Java层输入的Flag不正确，再结合这里，应该就是有坑，这个坑目测就是hook了某个函数 再从传入的参数来看，应该是read() 于是就翻啊翻，找啊找，找到一个小朋友...... 通常在自定义的函数里有异或操作往往说明这里是一个关键 注意前面有一个v5，其中的两个参数用在了后面的异或操作中，v3可能是某数组的起始地址，v10可能是长度 再进一步猜测，它是read()想到这里，我们把dest[]数组从so里拷贝出来 这里有个小技巧，可以使用Winhex的拷贝功能，找到偏移后，右键用C Source 写个简单的脚本异或一下 输出 到这里可以确定我们的猜测，so

```text
# coding = utf-8

data = [
    0x00, 0x00, 0x00, 0x00, 0x00, 0x1D, 0x1B, 0x48, 0x2C, 0x0C, 0x24, 0x02, 0x02, 0x09, 0x3A, 0x0B, 
    0x3B, 0x0E, 0x03, 0x3A, 0x39, 0x0C, 0x08, 0x11, 0x00, 0x00, 0x1A, 0x09, 0x0C, 0x29, 0x20, 0x58, 
    0x44, 0x00, 0x00]

old_flag = "<REDACTED_FLAG>"

def main():
    flag = []
    for i in range(len(old_flag)):
        flag.append(chr(ord(old_flag[i]) ^ data[i]))
    print "".join(flag)

if __name__ == '__main__':
    main()
```

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `20150CTF/simple-150/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/20150CTF/simple-150/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
