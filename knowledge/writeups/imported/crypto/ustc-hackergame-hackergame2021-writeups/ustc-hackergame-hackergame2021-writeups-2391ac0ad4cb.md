# 中国科学技术大学第八届信息安全大赛 个人题解 bjrjk

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E2E5D5093229A301`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/bjrjk/writeup.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/bjrjk/writeup.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

光把ASCII字符打码，十六进制Hex没打码没任何意义啊！！手动输进WinHex里或者010Editor里就完事了。

## Concept

光把ASCII字符打码，十六进制Hex没打码没任何意义啊！！手动输进WinHex里或者010Editor里就完事了。

## Objective

Reproduce the documented solution for 中国科学技术大学第八届信息安全大赛 个人题解 bjrjk and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Easy RSA
- Easy RSA (command 2)
- 轻度失忆
- 轻度失忆 (command 2)

## Tools

python, gdb, objdump, file, gmpy2, pycryptodome

## Phases

### analysis: Easy RSA

原脚本： 答案如下：

```python
import math
import sympy
from Crypto.Util.number import *

e = 65537

def get_p(): #威尔逊定理
    x = 11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391760451
    y = 11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391661439
    value_p = sympy.nextprime((math.factorial(y)) % x)  # Hint：这里直接计算会溢出，请你仔细观察 x 和 y 的特征
    return value_p

def get_q():
    value = [getPrime(256)]
    for i in range(1, 10):
        value.append(sympy.nextprime(value[i - 1]))
    print("value[-1] = ", value[-1])
    # value[-1] = 80096058210213458444437404275177554701604739094679033012396452382975889905967
    n = 1
    for i in range(10):
        n = n * value[i]
    q = getPrime(512)
    value_q = pow(q, e, n) #多素数RSA系统
    print("value_q = ", value_q)
    # value_q = 5591130088089053683141520294620171646179623062803708281023766040254675625012293743465254007970358536660934858789388093688621793201658889399155357407224541324547522479617669812322262372851929223461622559971534394847970366311206823328200747893961649255426063204482192349202005330622561575868946656570678176047822163692259375233925446556338917358118222905050574458037965803154233167594946713038301249145097770337253930655681648299249481985768272321820718607757023350742647019762122572886601905212830744868048802864679734428398229280780215896045509020793530842541217790352661324630048261329493088812057300480085895399922301827190211956061083460036781018660201163819104150988531352228650991733072010425499238731811243310625701946882701082178190402011133439065106720309788819
    return sympy.nextprime(q)

# this destroyes the rsa cryptosystem
p = get_p()
q = get_q()

m = int.from_bytes(open("flag.txt", "rb").read(), "big")
c = pow(m, e, p * q)
print("c = ", c)
# c = 110644875422336073350488613774418819991169603750711465190260581119043921549811353108399064284589038384540018965816137286856268590507418636799746759551009749004176545414118128330198437101472882906564195341277423007542422286760940374859966152871273887950174522820162832774361714668826122465471705166574184367478
```

### analysis: Easy RSA (command 2)

原脚本： 答案如下：

```python
import gmpy2, sympy
e = 65537
def get_p(): #https://blog.csdn.net/weixin_45859850/article/details/111462791
    # x, y is prime
    x = 11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391760451
    y = 11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391661439
    # (x-1)! % x = -1 % x
    result = gmpy2.powmod(-1, 1, x)
    for i in range(y+1, x):
        result = (gmpy2.invert(i, x) * result) % x
    return sympy.nextprime(result)

def get_q():
    value = [80096058210213458444437404275177554701604739094679033012396452382975889905967]
    for i in range(9):
        value.append(sympy.prevprime(value[i]))
    phi = 1
    n = 1
    for i in range(len(value)):
        phi *= value[i] - 1
        n *= value[i]
    d = gmpy2.invert(e, phi)
    c = 5591130088089053683141520294620171646179623062803708281023766040254675625012293743465254007970358536660934858789388093688621793201658889399155357407224541324547522479617669812322262372851929223461622559971534394847970366311206823328200747893961649255426063204482192349202005330622561575868946656570678176047822163692259375233925446556338917358118222905050574458037965803154233167594946713038301249145097770337253930655681648299249481985768272321820718607757023350742647019762122572886601905212830744868048802864679734428398229280780215896045509020793530842541217790352661324630048261329493088812057300480085895399922301827190211956061083460036781018660201163819104150988531352228650991733072010425499238731811243310625701946882701082178190402011133439065106720309788819
    m = pow(c, d, n)
    return sympy.nextprime(m)

p = get_p()
print(p)
q = get_q()
print(q)
n = p * q
phi = (p-1)*(q-1)
d = gmpy2.invert(e, phi)
c = 110644875422336073350488613774418819991169603750711465190260581119043921549811353108399064284589038384540018965816137286856268590507418636799746759551009749004176545414118128330198437101472882906564195341277423007542422286760940374859966152871273887950174522820162832774361714668826122465471705166574184367478
m = pow(c, d, n)
print((int(m)).to_bytes(200, "big"))
```

### analysis: 轻度失忆

编译后 ELF 文件的 .data 和 .rodata 段会被清零。 对于轻度失忆，我们需要保证存储的字符串不在.data和.rodata这两个静态数据段，这要求我们开的变量不能是匿名的，例如，不能直接用puts("Hello, world!");。因为匿名的数据肯定就存在了.rodata段。像官方题解那样一个一个putchar也没问题，但是就是有点麻烦。所以有什么好办法呢？ 答案如下： 为什么这道题能行得通呢？通过代码可以看出，缓冲区buf是一个自动变量，而对于自动变量，编译器会将其开在栈上。而对于栈变量的初始化，当初始化值的size较小时，编译器会将对其的初始化值硬编码到代码段中。例如，上面这段代码的Intel汇编为： 当自动变量的size超过某个limit后，如果还采用将初始化值硬编码到代码段的方法，会造成指令序列过长。因此，编译器就会继续自动把初始化值放到.rodata段。 例如，下面这个代码，可以看出缓冲区内要存储的字符数很多： 编译器会将其编译为： 对于"Hello, world!" 这个长度的字符串，还在第一种情况的范围之内。因此我们无需使用官方题解里比较麻烦的方法，哈哈

```c
#include
int main(){
    char buf[] = "Hello, world!";
    printf(buf);
}
```

### analysis: 轻度失忆 (command 2)

编译后 ELF 文件的 .data 和 .rodata 段会被清零。 对于轻度失忆，我们需要保证存储的字符串不在.data和.rodata这两个静态数据段，这要求我们开的变量不能是匿名的，例如，不能直接用puts("Hello, world!");。因为匿名的数据肯定就存在了.rodata段。像官方题解那样一个一个putchar也没问题，但是就是有点麻烦。所以有什么好办法呢？ 答案如下： 为什么这道题能行得通呢？通过代码可以看出，缓冲区buf是一个自动变量，而对于自动变量，编译器会将其开在栈上。而对于栈变量的初始化，当初始化值的size较小时，编译器会将对其的初始化值硬编码到代码段中。例如，上面这段代码的Intel汇编为： 当自动变量的size超过某个limit后，如果还采用将初始化值硬编码到代码段的方法，会造成指令序列过长。因此，编译器就会继续自动把初始化值放到.rodata段。 例如，下面这个代码，可以看出缓冲区内要存储的字符数很多： 编译器会将其编译为： 对于"Hello, world!" 这个长度的字符串，还在第一种情况的范围之内。因此我们无需使用官方题解里比较麻烦的方法，哈哈

```asm
main:
        lea     ecx, [esp+4]
        and     esp, -16
        push    DWORD PTR [ecx-4]
        push    ebp
        mov     ebp, esp
        push    ecx
        sub     esp, 32
        mov     DWORD PTR [ebp-22], 1819043144
        mov     DWORD PTR [ebp-18], 1998597231
        mov     DWORD PTR [ebp-14], 1684828783
        mov     WORD PTR [ebp-10], 33
        lea     eax, [ebp-22]
        push    eax
        call    printf
        add     esp, 16
        mov     eax, 0
        mov     ecx, DWORD PTR [ebp-4]
        leave
        lea     esp, [ecx-4]
        ret
```

### analysis: 轻度失忆 (command 3)

编译后 ELF 文件的 .data 和 .rodata 段会被清零。 对于轻度失忆，我们需要保证存储的字符串不在.data和.rodata这两个静态数据段，这要求我们开的变量不能是匿名的，例如，不能直接用puts("Hello, world!");。因为匿名的数据肯定就存在了.rodata段。像官方题解那样一个一个putchar也没问题，但是就是有点麻烦。所以有什么好办法呢？ 答案如下： 为什么这道题能行得通呢？通过代码可以看出，缓冲区buf是一个自动变量，而对于自动变量，编译器会将其开在栈上。而对于栈变量的初始化，当初始化值的size较小时，编译器会将对其的初始化值硬编码到代码段中。例如，上面这段代码的Intel汇编为： 当自动变量的size超过某个limit后，如果还采用将初始化值硬编码到代码段的方法，会造成指令序列过长。因此，编译器就会继续自动把初始化值放到.rodata段。 例如，下面这个代码，可以看出缓冲区内要存储的字符数很多： 编译器会将其编译为： 对于"Hello, world!" 这个长度的字符串，还在第一种情况的范围之内。因此我们无需使用官方题解里比较麻烦的方法，哈哈

```c
#include
int main(){
    char buf[] = "Hellabrgvwejgvbwejkvgbwejbgvewbgkjvnbwernbfgjkewbgjkvewrjgvbwerjkgvbwesbgvjewrsbkgjfvbwejgbvekjrgbvjkerdbscfsavdsbvewsgvbeswgvwesfgvwesgo, world!";
    printf(buf);
}
```

### analysis: 记忆清除

编译后 ELF 文件的 .text 段会被清零。 在看这道题之前，我们首先明确一下，根据这个编译选项可知，该程序是动态链接的。并且程序开启了PIE。 对于动态链接的程序，程序的入口点始终是动态链接器ld，由ld首先负责填好程序中共享对象的初始化[1]，使得对外部符号的引用得以成功进行。然后ld将程序控制权移交给_start，由_start调用libc_start_main，完成程序各静态数据段变量的构造，然后再将控制权移交给main，main执行完毕之后，再返回libc_start_main，完成程序各静态数据段变量的析构，并通过系统调用通知操作系统要求本进程终止运行[2][3][4]。 那一看就知道,.text清零了啥都别干了，肯定得换节啊，查手册[5][6]，找到了section。 好啊，那就换节名吧，换成什么呢，换成init吧，~~吉利啊~~。（我当时做这道题的时候，以为其他初始化函数也存在这个节里，但我刚做了个实验发现不是，是.init，加不加点是有区别的） 但是换成init节名，只是逃离了被清零的命运，不解决任何其他问题，没有在_start里注册，我于是又找啊找，找到了con

Documented artifact:
section ("section-name")
Normally, the compiler places the code it generates in the text section. Sometimes, however, you need additional sections, or you need certain particular functions to appear in special sections. The section attribute specifies that a function lives in a particular section. For example, the declaration:

extern void foobar (void) __attribute__ ((section ("bar")));
puts the function foobar in the bar section.

Some file formats do not support arbitrary sections so the section attribute is not available on all platforms. If you need to map the entire contents of a module to a particular section, consider using the facilities of the linker instead.

**Expected:** [----------------------------------registers-----------------------------------]
EAX: 0xf7fe7950 --> 0x565e6000 --> 0x464c457f 
EBX: 0xf7fe7000 --> 0x28f2c 
ECX: 0x0 
EDX: 0xf7fce520 (push   ebp)
ESI: 0xffc6698c --> 0xffc67f26 ("HOSTNAME=e646a85ed9d7")
EDI: 0x565e7070 (:	add    BYTE PTR [eax],al)
EBP: 0x0 
ESP: 0xffc66980 --> 0x1 
EIP: 0x565e7210 (:	add    BYTE PTR [ebx-0x7d],dl)
EFLAGS: 0x10247 (CARRY PARITY adjust ZERO sign trap INTERRUPT direction overflow)
[-------------------------------------code-------------------------------------]
   0x565e720a:	add    BYTE PTR [eax],al
   0x565e720c:	add    BYTE PTR [eax],al
   0x565e720e:	add    BYTE PTR [eax],al
=> 0x565e7210 :	add    BYTE PTR [ebx-0x7d],dl
   0x565e7213 :	in     al,dx
   0x565e7214 :	and    al,0xe8
   0x565e7216 :	xchg   esi,eax
   0x565e7217 :	(bad)
[------------------------------------stack-----------------------------------

### analysis: 记忆清除 (command 2)

编译后 ELF 文件的 .text 段会被清零。 在看这道题之前，我们首先明确一下，根据这个编译选项可知，该程序是动态链接的。并且程序开启了PIE。 对于动态链接的程序，程序的入口点始终是动态链接器ld，由ld首先负责填好程序中共享对象的初始化[1]，使得对外部符号的引用得以成功进行。然后ld将程序控制权移交给_start，由_start调用libc_start_main，完成程序各静态数据段变量的构造，然后再将控制权移交给main，main执行完毕之后，再返回libc_start_main，完成程序各静态数据段变量的析构，并通过系统调用通知操作系统要求本进程终止运行[2][3][4]。 那一看就知道,.text清零了啥都别干了，肯定得换节啊，查手册[5][6]，找到了section。 好啊，那就换节名吧，换成什么呢，换成init吧，~~吉利啊~~。（我当时做这道题的时候，以为其他初始化函数也存在这个节里，但我刚做了个实验发现不是，是.init，加不加点是有区别的） 但是换成init节名，只是逃离了被清零的命运，不解决任何其他问题，没有在_start里注册，我于是又找啊找，找到了con

Documented artifact:
constructor
destructor
constructor (priority)
destructor (priority)
The constructor attribute causes the function to be called automatically before execution enters main (). Similarly, the destructor attribute causes the function to be called automatically after main () completes or exit () is called. Functions with these attributes are useful for initializing data that is used implicitly during the execution of the program.

On some targets the attributes also accept an integer argument to specify a priority to control the order in which constructor and destructor functions are run. A constructor with a smaller priority number runs before a constructor with a larger priority number; the opposite relationship holds for destructors. Note that priorities 0-100 are reserved. So, if you have a constructor that allocates a resource and a destructor that deallocates the same resource, both functions typically have the same priority. The priorities for constructor and d

**Expected:** [----------------------------------registers-----------------------------------]
EAX: 0xf7fe7950 --> 0x565e6000 --> 0x464c457f 
EBX: 0xf7fe7000 --> 0x28f2c 
ECX: 0x0 
EDX: 0xf7fce520 (push   ebp)
ESI: 0xffc6698c --> 0xffc67f26 ("HOSTNAME=e646a85ed9d7")
EDI: 0x565e7070 (:	add    BYTE PTR [eax],al)
EBP: 0x0 
ESP: 0xffc66980 --> 0x1 
EIP: 0x565e7210 (:	add    BYTE PTR [ebx-0x7d],dl)
EFLAGS: 0x10247 (CARRY PARITY adjust ZERO sign trap INTERRUPT direction overflow)
[-------------------------------------code-------------------------------------]
   0x565e720a:	add    BYTE PTR [eax],al
   0x565e720c:	add    BYTE PTR [eax],al
   0x565e720e:	add    BYTE PTR [eax],al
=> 0x565e7210 :	add    BYTE PTR [ebx-0x7d],dl
   0x565e7213 :	in     al,dx
   0x565e7214 :	and    al,0xe8
   0x565e7216 :	xchg   esi,eax
   0x565e7217 :	(bad)
[------------------------------------stack-----------------------------------

### analysis: 记忆清除 (command 3)

编译后 ELF 文件的 .text 段会被清零。 在看这道题之前，我们首先明确一下，根据这个编译选项可知，该程序是动态链接的。并且程序开启了PIE。 对于动态链接的程序，程序的入口点始终是动态链接器ld，由ld首先负责填好程序中共享对象的初始化[1]，使得对外部符号的引用得以成功进行。然后ld将程序控制权移交给_start，由_start调用libc_start_main，完成程序各静态数据段变量的构造，然后再将控制权移交给main，main执行完毕之后，再返回libc_start_main，完成程序各静态数据段变量的析构，并通过系统调用通知操作系统要求本进程终止运行[2][3][4]。 那一看就知道,.text清零了啥都别干了，肯定得换节啊，查手册[5][6]，找到了section。 好啊，那就换节名吧，换成什么呢，换成init吧，~~吉利啊~~。（我当时做这道题的时候，以为其他初始化函数也存在这个节里，但我刚做了个实验发现不是，是.init，加不加点是有区别的） 但是换成init节名，只是逃离了被清零的命运，不解决任何其他问题，没有在_start里注册，我于是又找啊找，找到了con

```c
#include
#include
__attribute__((section("init"))) __attribute__((constructor))
void init_extra(){
	char buf[] = "Hello, world!";
	puts(buf);
	exit(0);
}
int main(){}
```

**Expected:** [----------------------------------registers-----------------------------------]
EAX: 0xf7fe7950 --> 0x565e6000 --> 0x464c457f 
EBX: 0xf7fe7000 --> 0x28f2c 
ECX: 0x0 
EDX: 0xf7fce520 (push   ebp)
ESI: 0xffc6698c --> 0xffc67f26 ("HOSTNAME=e646a85ed9d7")
EDI: 0x565e7070 (:	add    BYTE PTR [eax],al)
EBP: 0x0 
ESP: 0xffc66980 --> 0x1 
EIP: 0x565e7210 (:	add    BYTE PTR [ebx-0x7d],dl)
EFLAGS: 0x10247 (CARRY PARITY adjust ZERO sign trap INTERRUPT direction overflow)
[-------------------------------------code-------------------------------------]
   0x565e720a:	add    BYTE PTR [eax],al
   0x565e720c:	add    BYTE PTR [eax],al
   0x565e720e:	add    BYTE PTR [eax],al
=> 0x565e7210 :	add    BYTE PTR [ebx-0x7d],dl
   0x565e7213 :	in     al,dx
   0x565e7214 :	and    al,0xe8
   0x565e7216 :	xchg   esi,eax
   0x565e7217 :	(bad)
[------------------------------------stack-----------------------------------

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/bjrjk/writeup.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/bjrjk/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
