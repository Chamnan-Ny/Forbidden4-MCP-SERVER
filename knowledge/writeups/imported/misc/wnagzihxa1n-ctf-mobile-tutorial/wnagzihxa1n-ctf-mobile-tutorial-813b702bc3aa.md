# 2016AliCTF-LoopAndLoop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C814BC0557D6AF58`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2016XCTF-AliCTF/LoopAndLoop-100/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2016XCTF-AliCTF/LoopAndLoop-100/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 XCTF AliCTF
**Difficulty:** 

## Description

Jadx打开，发现关键的代码在这里 check()函数的定义 chec()函数为native函数 IDA载入对应so，修复一些类型并且重命名一些变量 逻辑很简单，我们输入数据，然后通过check()各种调用，在native中判断第二个参数，第二个参数传入的是99，并且获取了Java层的三个函数check1()，check2()，check3()的MethodID 接下来进行判断，通过Num_99的值调用不同的check*()函数 我们回过头看Java层的三个check*()函数，它们其实这只是做了加加减减的操作而已，然后再回头调用naive层的chec()，或者说，这其实就是个等差数列的求和 check1() check2() check3() 有一点奇怪的是，在所有代码中，我们并没有发现Num_99参数的对应操作，比如减1，减2等，如果这个参数不变化，递归过程就要爆栈了 再次回过头看native代码，这个函数调用了check*()，但是每个check*()函数都是有2个参数的，加上默认的3个应该是5个，但是这里只是显示了四个 我们知道，ARM传递参数会使用R0-R3，如果多的参数则使用栈传递，那么这里第5个参数是必然要使用栈传递了，我们观察最后一个压栈操作即可，最后一个压栈的操作是对R6寄存器进行处理，先减1，然后判断小于等于0，最后压栈进行参数传递，有一点要注意的是，R3是第三个参数，这个参数保存在栈中，为减1前的数据 也就是说，在2 * Num_99 % 3的时候，还未减一，而传递的参数为Num_99 - 1 相当于 那么接下来就看高中数列学的好不好了 我知道等差数列可以

## Concept

Jadx打开，发现关键的代码在这里 check()函数的定义 chec()函数为native函数 IDA载入对应so，修复一些类型并且重命名一些变量 逻辑很简单，我们输入数据，然后通过check()各种调用，在native中判断第二个参数，第二个参数传入的是99，并且获取了Java层的三个函数check1()，check2()，check3()的MethodID 接下来进行判断，通过Num_99的值调用不同的check*()函数 我们回过头看Java层的三个check*()函数，它们其实这只是做了加加减减的操作而已，然后再回头调用naive层的chec()，或者说，这其实就是个等差数列的求和 check1() check2() check3() 有一点奇怪的是，在所有代码中，我们并没有发现Num_99参数的对应操作，比如减1，减2等，如果这个参数不变化，递归过程就要爆栈了 再次回过头看native代码，这个函数调用了check*()，但是每个check*()函数都是有2个参数的，加上默认的3个应该是5个，但是这里只是显示了四个 我们知道，ARM传递参数会使用R0-R3，如果多的参数则使用栈传递，那么这里第5个参数是必然要使用栈传递了，我们观察最后一个压栈操作即可，最后一个压栈的操作是对R6寄存器进行处理，先减1，然后判断小于等于0，最后压栈进行参数传递，有一点要注意的是，R3是第三个参数，这个参数保存在栈中，为减1前的数据 也就是说，在2 * Num_99 % 3的时候，还未减一，而传递的参数为Num_99 - 1 相当于 那么接下来就看高中数列学的好不好了 我知道等差数列可以

## Objective

Reproduce the documented solution for 2016AliCTF-LoopAndLoop and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 分析
- 0x01 分析 (command 2)
- 0x01 分析 (command 3)

## Phases

### analysis: 0x01 分析

Jadx打开，发现关键的代码在这里 check()函数的定义 chec()函数为native函数 IDA载入对应so，修复一些类型并且重命名一些变量 逻辑很简单，我们输入数据，然后通过check()各种调用，在native中判断第二个参数，第二个参数传入的是99，并且获取了Java层的三个函数check1()，check2()，check3()的MethodID 接下来进行判断，通过Num_99的值调用不同的check*()函数 我们回过头看Java层的三个check*()函数，它们其实这只是做了加加减减的操作而已，然后再回头调用naive层的chec()，或者说，这其实就是个等差数列的求和 check1() check2() check3() 有一点奇怪的是，在所有代码中，我们并没有发现Num_99参数的对应操作，比如减1，减2等，如果这个参数不变化，递归过程就要爆栈了 再次回过头看native代码，这个函数调用了check*()，但是每个check*()函数都是有2个参数的，加上默认的3个应该是5个，但是这里只是显示了四个 我们知道，ARM传递参数会使用R0-R3，如果多的参数则使

Documented artifact:
public int check(int input, int s) {
    return chec(input, s);
}

**Expected:** public native int chec(int i, int i2);
...
236492408

### analysis: 0x01 分析 (command 2)

Jadx打开，发现关键的代码在这里 check()函数的定义 chec()函数为native函数 IDA载入对应so，修复一些类型并且重命名一些变量 逻辑很简单，我们输入数据，然后通过check()各种调用，在native中判断第二个参数，第二个参数传入的是99，并且获取了Java层的三个函数check1()，check2()，check3()的MethodID 接下来进行判断，通过Num_99的值调用不同的check*()函数 我们回过头看Java层的三个check*()函数，它们其实这只是做了加加减减的操作而已，然后再回头调用naive层的chec()，或者说，这其实就是个等差数列的求和 check1() check2() check3() 有一点奇怪的是，在所有代码中，我们并没有发现Num_99参数的对应操作，比如减1，减2等，如果这个参数不变化，递归过程就要爆栈了 再次回过头看native代码，这个函数调用了check*()，但是每个check*()函数都是有2个参数的，加上默认的3个应该是5个，但是这里只是显示了四个 我们知道，ARM传递参数会使用R0-R3，如果多的参数则使

Documented artifact:
if ( Num_99 - 1 <= 0 )
    result = vInput;
else
    result = _JNIEnv::CallIntMethod(vEnv, jobject, (int)*(&jMethodID_check1 + 2 * Num_99 % 3), vInput);

**Expected:** public native int chec(int i, int i2);
...
236492408

### analysis: 0x01 分析 (command 3)

Jadx打开，发现关键的代码在这里 check()函数的定义 chec()函数为native函数 IDA载入对应so，修复一些类型并且重命名一些变量 逻辑很简单，我们输入数据，然后通过check()各种调用，在native中判断第二个参数，第二个参数传入的是99，并且获取了Java层的三个函数check1()，check2()，check3()的MethodID 接下来进行判断，通过Num_99的值调用不同的check*()函数 我们回过头看Java层的三个check*()函数，它们其实这只是做了加加减减的操作而已，然后再回头调用naive层的chec()，或者说，这其实就是个等差数列的求和 check1() check2() check3() 有一点奇怪的是，在所有代码中，我们并没有发现Num_99参数的对应操作，比如减1，减2等，如果这个参数不变化，递归过程就要爆栈了 再次回过头看native代码，这个函数调用了check*()，但是每个check*()函数都是有2个参数的，加上默认的3个应该是5个，但是这里只是显示了四个 我们知道，ARM传递参数会使用R0-R3，如果多的参数则使

Documented artifact:
public int check1(int input, int s) {
    int t = input;
    for (int i = 1; i < 100; i++) {
        t += i;
    }
    return chec(t, s);
}

**Expected:** public native int chec(int i, int i2);
...
236492408

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2016XCTF-AliCTF/LoopAndLoop-100/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2016XCTF-AliCTF/LoopAndLoop-100/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
