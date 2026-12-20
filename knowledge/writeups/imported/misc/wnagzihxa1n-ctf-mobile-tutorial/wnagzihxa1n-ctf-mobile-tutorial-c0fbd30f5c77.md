# 2015海峡两岸CTF-一个APK，逆向试试吧

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D227500E4C4CB72D`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2015海峡两岸CTF/一个APK，逆向试试吧ndk/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2015海峡两岸CTF/一个APK，逆向试试吧ndk/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2015海峡两岸CTF
**Difficulty:** 

## Description

JEB里可以看出，调用了一个so，把输入的字符串传进so里的一个函数进行验证，验证成功弹出输入的字符串，相当于字符串就是Flag 使用IDA载入so，发现有JNI_OnLoad()，猜测有动态注册，跟入 找到动态注册的函数表 每个Item有三个数据，下面的hello()函数并没有什么实际意义，重点是上面这个abcdefghijklmn() 明确这里是动态注册后，双击abcdefghijklmn()跳转，修改函数名为Java_com_testFlag() 首先对长度进行判断，长度必须0x10，也就是16字节 在判断完长度后，如果长度为0x10，进入第一个循环计算，此时R6相当于计数器，起始为0，到8结束，也就是循环八次，R2为传入字符串的首地址，然后计算出结果存储在s2里 总结就是 计算完前8字节的数据后，获取seed字符串进行对比 seed字符串的定义 第一部分对比成功，进入第二部分的对比，先获取Java层的一个Class 获取类Calc的方法calcKey()的MethodID 获取类Calc的方法calcKey()的字段key的FieldID 通过FieldID获取Field，并将Java的String类型数据转为C语言的char字符串数组 进入第二部分的计算循环，计算规则和第一部分一样 还原成C语言 将两部分进行对比 总结整个对比过程：将输入的16字节字符串进行处理，然后使用两个8字节字符串与处理过后的输入数据进行对比 写个程序来处理 输出 把这串字符串输入CrackMe进入验证，弹出Wrong Flag 再回过头来分析，猜测可能是JNI_OnLoad()里有什么函数对字

## Concept

JEB里可以看出，调用了一个so，把输入的字符串传进so里的一个函数进行验证，验证成功弹出输入的字符串，相当于字符串就是Flag 使用IDA载入so，发现有JNI_OnLoad()，猜测有动态注册，跟入 找到动态注册的函数表 每个Item有三个数据，下面的hello()函数并没有什么实际意义，重点是上面这个abcdefghijklmn() 明确这里是动态注册后，双击abcdefghijklmn()跳转，修改函数名为Java_com_testFlag() 首先对长度进行判断，长度必须0x10，也就是16字节 在判断完长度后，如果长度为0x10，进入第一个循环计算，此时R6相当于计数器，起始为0，到8结束，也就是循环八次，R2为传入字符串的首地址，然后计算出结果存储在s2里 总结就是 计算完前8字节的数据后，获取seed字符串进行对比 seed字符串的定义 第一部分对比成功，进入第二部分的对比，先获取Java层的一个Class 获取类Calc的方法calcKey()的MethodID 获取类Calc的方法calcKey()的字段key的FieldID 通过FieldID获取Field，并将Java的String类型数据转为C语言的char字符串数组 进入第二部分的计算循环，计算规则和第一部分一样 还原成C语言 将两部分进行对比 总结整个对比过程：将输入的16字节字符串进行处理，然后使用两个8字节字符串与处理过后的输入数据进行对比 写个程序来处理 输出 把这串字符串输入CrackMe进入验证，弹出Wrong Flag 再回过头来分析，猜测可能是JNI_OnLoad()里有什么函数对字

## Objective

Reproduce the documented solution for 2015海峡两岸CTF-一个APK，逆向试试吧 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 静态分析
- 0x01 静态分析 (command 2)
- 0x01 静态分析 (command 3)

## Tools

radare2

## Phases

### analysis: 0x01 静态分析

JEB里可以看出，调用了一个so，把输入的字符串传进so里的一个函数进行验证，验证成功弹出输入的字符串，相当于字符串就是Flag 使用IDA载入so，发现有JNI_OnLoad()，猜测有动态注册，跟入 找到动态注册的函数表 每个Item有三个数据，下面的hello()函数并没有什么实际意义，重点是上面这个abcdefghijklmn() 明确这里是动态注册后，双击abcdefghijklmn()跳转，修改函数名为Java_com_testFlag() 首先对长度进行判断，长度必须0x10，也就是16字节 在判断完长度后，如果长度为0x10，进入第一个循环计算，此时R6相当于计数器，起始为0，到8结束，也就是循环八次，R2为传入字符串的首地址，然后计算出结果存储在s2里 总结就是 计算完前8字节的数据后，获取seed字符串进行对比 seed字符串的定义 第一部分对比成功，进入第二部分的对比，先获取Java层的一个Class 获取类Calc的方法calcKey()的MethodID 获取类Calc的方法calcKey()的字段key的FieldID 通过FieldID获取Field，并将

Documented artifact:
.data:7386400C off_7386400C    DCD aTestflag           ; DATA XREF: JNI_OnLoad+68o
.data:7386400C                                         ; .text:off_73861258o
.data:7386400C                                         ; "testFlag"
.data:73864010                 DCD aLjavaLangStr_0     ; "(Ljava/lang/String;)Z"
.data:73864014                 DCD abcdefghijklmn+1
.data:73864018                 DCD aHello              ; "hello"
.data:7386401C                 DCD aLjavaLangStr_1     ; "()Ljava/lang/String;"
.data:73864020                 DCD native_hello+1

**Expected:** .data:00004004 A5 28 00 00 seed            DCD aQflmnFh            ; DATA XREF: Java_com_testFlag+64o
.data:00004004                                                     ; __init_my+Co ...
.data:00004004                                                     ; "QflMn`fH"
...
QgnPrelO4cRackEr

### analysis: 0x01 静态分析 (command 2)

JEB里可以看出，调用了一个so，把输入的字符串传进so里的一个函数进行验证，验证成功弹出输入的字符串，相当于字符串就是Flag 使用IDA载入so，发现有JNI_OnLoad()，猜测有动态注册，跟入 找到动态注册的函数表 每个Item有三个数据，下面的hello()函数并没有什么实际意义，重点是上面这个abcdefghijklmn() 明确这里是动态注册后，双击abcdefghijklmn()跳转，修改函数名为Java_com_testFlag() 首先对长度进行判断，长度必须0x10，也就是16字节 在判断完长度后，如果长度为0x10，进入第一个循环计算，此时R6相当于计数器，起始为0，到8结束，也就是循环八次，R2为传入字符串的首地址，然后计算出结果存储在s2里 总结就是 计算完前8字节的数据后，获取seed字符串进行对比 seed字符串的定义 第一部分对比成功，进入第二部分的对比，先获取Java层的一个Class 获取类Calc的方法calcKey()的MethodID 获取类Calc的方法calcKey()的字段key的FieldID 通过FieldID获取Field，并将

Documented artifact:
.text:73861022                 BLX     strlen
.text:73861026                 MOVS    R4, #0
.text:73861028                 CMP     R0, #0x10
.text:7386102A                 BEQ     loc_7386102E

**Expected:** .data:00004004 A5 28 00 00 seed            DCD aQflmnFh            ; DATA XREF: Java_com_testFlag+64o
.data:00004004                                                     ; __init_my+Co ...
.data:00004004                                                     ; "QflMn`fH"
...
QgnPrelO4cRackEr

### analysis: 0x01 静态分析 (command 3)

JEB里可以看出，调用了一个so，把输入的字符串传进so里的一个函数进行验证，验证成功弹出输入的字符串，相当于字符串就是Flag 使用IDA载入so，发现有JNI_OnLoad()，猜测有动态注册，跟入 找到动态注册的函数表 每个Item有三个数据，下面的hello()函数并没有什么实际意义，重点是上面这个abcdefghijklmn() 明确这里是动态注册后，双击abcdefghijklmn()跳转，修改函数名为Java_com_testFlag() 首先对长度进行判断，长度必须0x10，也就是16字节 在判断完长度后，如果长度为0x10，进入第一个循环计算，此时R6相当于计数器，起始为0，到8结束，也就是循环八次，R2为传入字符串的首地址，然后计算出结果存储在s2里 总结就是 计算完前8字节的数据后，获取seed字符串进行对比 seed字符串的定义 第一部分对比成功，进入第二部分的对比，先获取Java层的一个Class 获取类Calc的方法calcKey()的MethodID 获取类Calc的方法calcKey()的字段key的FieldID 通过FieldID获取Field，并将

Documented artifact:
.text:73861030
.text:73861030 loc_73861030
.text:73861030                 LDR     R2, [SP,#8]
.text:73861032                 ADD     R1, SP, #20 ; s2
.text:73861034                 LDRB    R3, [R2,R6]
.text:73861036                 SUBS    R3, R3, R6
.text:73861038                 STRB    R3, [R6,R1]
.text:7386103A                 ADDS    R6, #1
.text:7386103C                 CMP     R6, #8
.text:7386103E                 BNE     loc_73861

**Expected:** .data:00004004 A5 28 00 00 seed            DCD aQflmnFh            ; DATA XREF: Java_com_testFlag+64o
.data:00004004                                                     ; __init_my+Co ...
.data:00004004                                                     ; "QflMn`fH"
...
QgnPrelO4cRackEr

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2015海峡两岸CTF/一个APK，逆向试试吧ndk/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2015海峡两岸CTF/一个APK，逆向试试吧ndk/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
