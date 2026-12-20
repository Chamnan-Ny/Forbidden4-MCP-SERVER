# 2016LCTF-easyeasy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6FEF61FAFE476C95`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2016LCTF/easyeasy-200/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2016LCTF/easyeasy-200/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2016 LCTF
**Difficulty:** 

## Description

2016年LCTF的第二道Mobile题，分值200，有言在先，本百分之九十九靠着自己多年酱油选手的灵感

## Concept

2016年LCTF的第二道Mobile题，分值200，有言在先，本百分之九十九靠着自己多年酱油选手的灵感

## Objective

Reproduce the documented solution for 2016LCTF-easyeasy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 分析
- 0x01 分析 (command 2)
- 0x01 分析 (command 3)

## Tools

radare2

## Phases

### analysis: 0x01 分析

Jadx载入样本，先判断了输入字符串的长度，然后对字符串进行处理，最后调用函数进行校验 调用Format类的函数进行处理，这里写了这么多个，肯定在后面会用到，不然出题人吃饱撑着写这么多 check()函数里显示检测了模拟器，所以直接运行在真机上，然后调用native函数进行校验 IDA载入so，先看checkEmulator()函数，这个函数并没有做其它操作，只是根据传入的值返回 同时，我们看到还有一个checkPasswd()函数 我们进行简单的分析，可以看出来中间用到了某种加密操作 在对整个校验函数有了简单的认识后，进行深入分析 在翻了几下之后，发现这几个函数并没有太大关系，我们需要关注的是 找到v22 - 12的定义就是vInput_，v20在后面会有操作，所以应该是输出 跟进去 这明显的Base64算法，那么分析到这里就可以回去了 最后的对比 这里调用sub_7B10，可以跟进去 调用memcpy()函数进行对比，那么现在关键的就是secret 使用交叉引用，找到一处对secret的调用 从第二个字符串来看，这是Base64算法无误了 那么分析到这，我们可以逆推一下，首先将dH

Documented artifact:
sub_91C0(&v23, &unk_19D7F, &v22);
sub_7118(&v23, input_chars_new, num_33);
sub_8740(*v21 - 12);
sub_8740(v23 - 12);

**Expected:** j_j_j__Z7encryptPKcj(v20, v22, *(v22 - 12));

### analysis: 0x01 分析 (command 2)

Jadx载入样本，先判断了输入字符串的长度，然后对字符串进行处理，最后调用函数进行校验 调用Format类的函数进行处理，这里写了这么多个，肯定在后面会用到，不然出题人吃饱撑着写这么多 check()函数里显示检测了模拟器，所以直接运行在真机上，然后调用native函数进行校验 IDA载入so，先看checkEmulator()函数，这个函数并没有做其它操作，只是根据传入的值返回 同时，我们看到还有一个checkPasswd()函数 我们进行简单的分析，可以看出来中间用到了某种加密操作 在对整个校验函数有了简单的认识后，进行深入分析 在翻了几下之后，发现这几个函数并没有太大关系，我们需要关注的是 找到v22 - 12的定义就是vInput_，v20在后面会有操作，所以应该是输出 跟进去 这明显的Base64算法，那么分析到这里就可以回去了 最后的对比 这里调用sub_7B10，可以跟进去 调用memcpy()函数进行对比，那么现在关键的就是secret 使用交叉引用，找到一处对secret的调用 从第二个字符串来看，这是Base64算法无误了 那么分析到这，我们可以逆推一下，首先将dH

Documented artifact:
-00000028 vInput_         DCD ?
-00000024 var_24          DCB 4 dup(?)
-00000020 var_20          DCB ?
-0000001F                 DCB ? ; undefined
-0000001E                 DCB ? ; undefined
-0000001D                 DCB ? ; undefined
-0000001C var_1C

**Expected:** j_j_j__Z7encryptPKcj(v20, v22, *(v22 - 12));

### analysis: 0x01 分析 (command 3)

Jadx载入样本，先判断了输入字符串的长度，然后对字符串进行处理，最后调用函数进行校验 调用Format类的函数进行处理，这里写了这么多个，肯定在后面会用到，不然出题人吃饱撑着写这么多 check()函数里显示检测了模拟器，所以直接运行在真机上，然后调用native函数进行校验 IDA载入so，先看checkEmulator()函数，这个函数并没有做其它操作，只是根据传入的值返回 同时，我们看到还有一个checkPasswd()函数 我们进行简单的分析，可以看出来中间用到了某种加密操作 在对整个校验函数有了简单的认识后，进行深入分析 在翻了几下之后，发现这几个函数并没有太大关系，我们需要关注的是 找到v22 - 12的定义就是vInput_，v20在后面会有操作，所以应该是输出 跟进去 这明显的Base64算法，那么分析到这里就可以回去了 最后的对比 这里调用sub_7B10，可以跟进去 调用memcpy()函数进行对比，那么现在关键的就是secret 使用交叉引用，找到一处对secret的调用 从第二个字符串来看，这是Base64算法无误了 那么分析到这，我们可以逆推一下，首先将dH

Documented artifact:
v14 = *v20;
v15 = sub_7B10(&secret, v14);

**Expected:** j_j_j__Z7encryptPKcj(v20, v22, *(v22 - 12));

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2016LCTF/easyeasy-200/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2016LCTF/easyeasy-200/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
