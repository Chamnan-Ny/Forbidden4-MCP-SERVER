# easyre

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5CE52BCCAB2088E`
> Repository: Nu1LCTF/n1ctf-2020
> Original path: RE/easyRE/WriteUp/easyre.md
> Source: https://github.com/Nu1LCTF/n1ctf-2020/blob/f94ed856f201171b6e9978b3b22a087a7b3e744e/RE/easyRE/WriteUp/easyre.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** N 1 CTF 2020
**Difficulty:** 

## Description

flag长度是63 在vm_init中申请内存读入opcode并初始化了寄存器和内存. 在vm_finit中释放了申请的内存空间 查看vm_run发现看不到全部伪代码 查看initterm的函数项,发现一个可疑函数 这个函数hook了WaitForMultipleObjects,还有一个简单的反调试 核心代码在vm_run中,但是ida pro的decompiler不能反编译exception handling https://www.hex-rays.com/products/decompiler/manual/limit.shtml 这里我创建了一个新的段,然后将exception handling patch到这个段,将每一个exception handling创建一个函数来查看伪代码的. 根据伪代码写出虚拟机指令的反汇编脚本: 查看0x40006660这个地址发现是flag的地址,将0x40006660全部替换成(unsigned int)&flag即可 代码分为两部分,一部分是加密,另一部分是检验加密后的结果 分析检验部分 反汇编脚本输出是类C语言的语法格式,可以编译成更好阅读的形式. 得到一些表达式 使用z3解出值 分析加密部分,发现有循环展开,优化得到代码 加密算法比较简单,可以直接写解密算法,也可以使用z3求解 最后得到flag

## Concept

flag长度是63 在vm_init中申请内存读入opcode并初始化了寄存器和内存. 在vm_finit中释放了申请的内存空间 查看vm_run发现看不到全部伪代码 查看initterm的函数项,发现一个可疑函数 这个函数hook了WaitForMultipleObjects,还有一个简单的反调试 核心代码在vm_run中,但是ida pro的decompiler不能反编译exception handling https://www.hex-rays.com/products/decompiler/manual/limit.shtml 这里我创建了一个新的段,然后将exception handling patch到这个段,将每一个exception handling创建一个函数来查看伪代码的. 根据伪代码写出虚拟机指令的反汇编脚本: 查看0x40006660这个地址发现是flag的地址,将0x40006660全部替换成(unsigned int)&flag即可 代码分为两部分,一部分是加密,另一部分是检验加密后的结果 分析检验部分 反汇编脚本输出是类C语言的语法格式,可以编译成更好阅读的形式. 得到一些表达式 使用z3解出值 分析加密部分,发现有循环展开,优化得到代码 加密算法比较简单,可以直接写解密算法,也可以使用z3求解 最后得到flag

## Objective

Reproduce the documented solution for easyre and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- easyre
- easyre (command 2)
- easyre (command 3)

## Tools

python

## Phases

### analysis: easyre

flag长度是63 在vm_init中申请内存读入opcode并初始化了寄存器和内存. 在vm_finit中释放了申请的内存空间 查看vm_run发现看不到全部伪代码 查看initterm的函数项,发现一个可疑函数 这个函数hook了WaitForMultipleObjects,还有一个简单的反调试 核心代码在vm_run中,但是ida pro的decompiler不能反编译exception handling https://www.hex-rays.com/products/decompiler/manual/limit.shtml 这里我创建了一个新的段,然后将exception handling patch到这个段,将每一个exception handling创建一个函数来查看伪代码的. 根据伪代码写出虚拟机指令的反汇编脚本: 查看0x40006660这个地址发现是flag的地址,将0x40006660全部替换成(unsigned int)&flag即可 代码分为两部分,一部分是加密,另一部分是检验加密后的结果 分析检验部分 反汇编脚本输出是类C语言的语法格式,可以编译成更好阅

```python
import binascii

rip = 0
f=open('opcode.bin','rb')
t=f.read()
opcode=[((t[i+3]>= 4;')
    
    elif opcode_type==opcode_type_id[5]:
        if opcode_a1==0x800000:
            if opcode_a2==0x400:
                print('reg_3 <<= 4;')

    elif opcode_type==opcode_type_id[6]:
        if opcode_a1==0x300000:
            if opcode_a2==0x400:
                print('reg_3 |= reg_2;')

    elif opcode_type==opcode_type_id[7]:
        if opcode_a1==0x900000:
            if opcode_a2==0x101:
                print('tmp = (unsigned char*)&reg_1; *tmp ^= memory[ %s + 0x100 ];'%(hex(arg1)))
    
    elif opcode_type==opcode_type_id[8]:
        if opcode_a1==0x800000:
            if opcode_a2==0x100:
                print('eflag = reg_1 - %s;'%(hex(arg1)))
    
    elif opcode_type==opcode_type_id[9]:
        tmp = opcode_type_id[arg1]
        opcode_type_id[arg1] = opcode_type_id[arg2]
        opcode_type_id[arg2] = tmp

        #print('swap SCOPE_TABLE[ %d ] , SCOPE_TABLE[ %d ]'%(arg1,arg2))

    elif opcode_type==opcode_type_id[10]:
        if arg1==1:
            print('goto xxx')
        else:
            print('if(!eflag) goto LABLE_%d;'%tot)
        
        tag=0

    elif opcode_type==opcode_type_id[11]:
        print('ret reg_1 == 1;')

    rip += 3
    t
```

**Expected:** [0x6e,0x31,0x63,0x74,0x66,0x7b,0x65,0xc8,0x9c,0x3a,0x62,0xff,0xbc,0x3d,0x6e,0xfb,0xde,0x1b,0x58,0x99,0xcc,0x2a,0x6f,0x8a,0x7f,0x0a,0x52,0x49,0x1d,0x22,0x76,0x8b,0x7f,0x18,0x47,0xf9,0xed,0x29,0x6d,0x2b,0xbf,0x03,0x44,0x4a,0xde,0x37,0x68,0xe9,0x1d,0x37,0x7e,0xfb,0xbe,0x1b,0x49,0xe8,0xdd,0x3d,0x74,0x3b,0x4f,0x5a,0x7d]

### analysis: easyre (command 2)

flag长度是63 在vm_init中申请内存读入opcode并初始化了寄存器和内存. 在vm_finit中释放了申请的内存空间 查看vm_run发现看不到全部伪代码 查看initterm的函数项,发现一个可疑函数 这个函数hook了WaitForMultipleObjects,还有一个简单的反调试 核心代码在vm_run中,但是ida pro的decompiler不能反编译exception handling https://www.hex-rays.com/products/decompiler/manual/limit.shtml 这里我创建了一个新的段,然后将exception handling patch到这个段,将每一个exception handling创建一个函数来查看伪代码的. 根据伪代码写出虚拟机指令的反汇编脚本: 查看0x40006660这个地址发现是flag的地址,将0x40006660全部替换成(unsigned int)&flag即可 代码分为两部分,一部分是加密,另一部分是检验加密后的结果 分析检验部分 反汇编脚本输出是类C语言的语法格式,可以编译成更好阅

Documented artifact:
flag[0]+flag[1]+flag[2]+flag[3]+flag[4]+flag[5]+flag[6]==700
flag[0]+flag[1]+flag[2]+flag[3]+flag[4]+flag[5]+flag[6]-flag[7]==500
flag[0]+flag[1]+flag[2]+flag[3]+flag[4]+flag[5]+flag[6]+flag[7]+flag[8]==1056
flag[0]+flag[1]+flag[2]+flag[3]+flag[4]+flag[5]+flag[6]+flag[7]+flag[8]-flag[9]==998
flag[0]+flag[1]+flag[2]+flag[3]+flag[4]+flag[5]+flag[6]+flag[7]+flag[8]+flag[9]+flag[10]==1212
flag[0]+flag[1]+flag[2]+flag[3]+flag[4]+flag[5]+flag[6]+flag[7]+flag[8]+flag[9]+flag[10]+flag[11]==1467
flag[0]+flag[1]+flag[2]+flag[3]+flag[4]+flag[5]+flag[6]+flag[7]+flag[8]+flag[9]+flag[10]+flag[11]-flag[12]==1279
....
....
....
flag[0]+flag[1]+flag[2]+flag[3]+flag[4]+flag[5]+flag[6]+flag[7]+flag[8]+flag[9]+flag[10]+flag[11]+flag[12]+flag[13]+flag[14]+flag[15]+flag[16]+flag[17]+flag[18]+flag[19]+flag[20]+flag[21]+flag[22]+flag[23]+flag[24]+flag[25]+flag[26]+flag[27]+flag[28]+flag[29]+flag[30]+flag[31]+flag[32]+flag[33]+flag[34]+flag[35]+flag[36]+flag[37]+flag[38]+flag[39]+flag[40

**Expected:** [0x6e,0x31,0x63,0x74,0x66,0x7b,0x65,0xc8,0x9c,0x3a,0x62,0xff,0xbc,0x3d,0x6e,0xfb,0xde,0x1b,0x58,0x99,0xcc,0x2a,0x6f,0x8a,0x7f,0x0a,0x52,0x49,0x1d,0x22,0x76,0x8b,0x7f,0x18,0x47,0xf9,0xed,0x29,0x6d,0x2b,0xbf,0x03,0x44,0x4a,0xde,0x37,0x68,0xe9,0x1d,0x37,0x7e,0xfb,0xbe,0x1b,0x49,0xe8,0xdd,0x3d,0x74,0x3b,0x4f,0x5a,0x7d]

### analysis: easyre (command 3)

flag长度是63 在vm_init中申请内存读入opcode并初始化了寄存器和内存. 在vm_finit中释放了申请的内存空间 查看vm_run发现看不到全部伪代码 查看initterm的函数项,发现一个可疑函数 这个函数hook了WaitForMultipleObjects,还有一个简单的反调试 核心代码在vm_run中,但是ida pro的decompiler不能反编译exception handling https://www.hex-rays.com/products/decompiler/manual/limit.shtml 这里我创建了一个新的段,然后将exception handling patch到这个段,将每一个exception handling创建一个函数来查看伪代码的. 根据伪代码写出虚拟机指令的反汇编脚本: 查看0x40006660这个地址发现是flag的地址,将0x40006660全部替换成(unsigned int)&flag即可 代码分为两部分,一部分是加密,另一部分是检验加密后的结果 分析检验部分 反汇编脚本输出是类C语言的语法格式,可以编译成更好阅

Documented artifact:
for (int i = 0; i > 4) | ((flag[i * 2] & 0xf) > 4) | ((flag[(i * 2) + 1] & 0xf) << 4);
		flag[(i * 2) + 1] ^= a;
		a = flag[(i * 2) + 1];
	}
}

**Expected:** [0x6e,0x31,0x63,0x74,0x66,0x7b,0x65,0xc8,0x9c,0x3a,0x62,0xff,0xbc,0x3d,0x6e,0xfb,0xde,0x1b,0x58,0x99,0xcc,0x2a,0x6f,0x8a,0x7f,0x0a,0x52,0x49,0x1d,0x22,0x76,0x8b,0x7f,0x18,0x47,0xf9,0xed,0x29,0x6d,0x2b,0xbf,0x03,0x44,0x4a,0xde,0x37,0x68,0xe9,0x1d,0x37,0x7e,0xfb,0xbe,0x1b,0x49,0xe8,0xdd,0x3d,0x74,0x3b,0x4f,0x5a,0x7d]

## Source

- Repository: `Nu1LCTF/n1ctf-2020`
- Path: `RE/easyRE/WriteUp/easyre.md`
- Commit: `f94ed856f201171b6e9978b3b22a087a7b3e744e`
- URL: https://github.com/Nu1LCTF/n1ctf-2020/blob/f94ed856f201171b6e9978b3b22a087a7b3e744e/RE/easyRE/WriteUp/easyre.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
