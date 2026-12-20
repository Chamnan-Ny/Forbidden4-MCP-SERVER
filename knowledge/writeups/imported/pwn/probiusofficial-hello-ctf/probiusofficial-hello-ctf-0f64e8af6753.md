# PWN】AWD技巧

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F23A5D2391CFD16D`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-awd/awd_pwn.exp.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-awd/awd_pwn.exp.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** Hello CTF
**Difficulty:** 

## Description

这个其实就没什么好说的了，和常规CTF那是一模一样的，比较大的区别应该就是AWD中的PWN一般很少会出堆题，主要是因为太好修了。。。为了应对这个问题，出题人也经常会将堆和栈结合在一起出，比较经典的就是setcontext、打environ指针之类的方法，具体怎么修我们下文中会提。

## Concept

这个其实就没什么好说的了，和常规CTF那是一模一样的，比较大的区别应该就是AWD中的PWN一般很少会出堆题，主要是因为太好修了。。。为了应对这个问题，出题人也经常会将堆和栈结合在一起出，比较经典的就是setcontext、打environ指针之类的方法，具体怎么修我们下文中会提。

## Objective

Reproduce the documented solution for PWN】AWD技巧 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 有源码时的基础修复
- 常规补丁
- 常规补丁 (command 2)
- 替换PLT|GOT修复

## Tools

python, pwntools

## Phases

### analysis: 有源码时的基础修复

先考虑有源码时的修复，这个其实很好操作，主要是熟练gcc g++的各种指令，还有就是要能快速发现漏洞点，由于pwn题中经常是溢出类题型和UAF类题型偏多，所以要分别考虑这两种情况，先看有码的溢出类题型（要非常注意strcat strcpy等会造成off by null的函数 像这种那肯定是改%s为%23s，不能有更长的了，或者适当增扩buf的大小，而且它方法也是类似的，有源码的情况下那可太好修复了

```c
int main(){
    char buf[24];
    scanf("%s", buf);
    return 0;
}
```

### analysis: 常规补丁

好这是上面是第一个最简单的patch修改指令，下面我们来一个难点的，对于scanf("%s")我们应该如何patch？ 我搜了很多其他师傅的思路，第一个是利用eh_frame段，这个段在程序正常运行的时候一般用不到，但是它是被赋予了X权限的，也就是说可执行，你比如说对于这个 这里call了isoc99_scanf的PLT，那么我们在eh_frame上自己写一个函数，让它call到我们自己的函数上去，而我们自己的函数我们就严格限制输入大小，注意这里传入的第二个参数为缓冲区地址 我们这里非常简单暴力，自己通过syscall来输入，然后我们去修改eh_frame，编写如下脚本用于生成字节码 然后去修改 call scanf 最后，修改call scanf到call eh_frame上来，由于这里我们开了PIE，所以需要call一个相对坐标 先看看原本的地方 我们需要把这个函数除了对我们有用的部分全部劫持到我们在eh_frame上的代码，多余的部分全部改为nop 这是我改完以后的，主要就是lea r15, qword_2050这个点，我们需要使用相对寻址来计算目标代码的位置，生成opcode的

```python
from pwn import *

context.arch = 'amd64'

code = '''
	xor rdi, rdi
	mov rdx, 23
	xor rax, rax
	syscall
	ret
'''

for i in list(asm(code, arch='amd64')):
	print(hex(i)[2:].rjust(2, '0'), end = ' ')
print()
```

### analysis: 常规补丁 (command 2)

好这是上面是第一个最简单的patch修改指令，下面我们来一个难点的，对于scanf("%s")我们应该如何patch？ 我搜了很多其他师傅的思路，第一个是利用eh_frame段，这个段在程序正常运行的时候一般用不到，但是它是被赋予了X权限的，也就是说可执行，你比如说对于这个 这里call了isoc99_scanf的PLT，那么我们在eh_frame上自己写一个函数，让它call到我们自己的函数上去，而我们自己的函数我们就严格限制输入大小，注意这里传入的第二个参数为缓冲区地址 我们这里非常简单暴力，自己通过syscall来输入，然后我们去修改eh_frame，编写如下脚本用于生成字节码 然后去修改 call scanf 最后，修改call scanf到call eh_frame上来，由于这里我们开了PIE，所以需要call一个相对坐标 先看看原本的地方 我们需要把这个函数除了对我们有用的部分全部劫持到我们在eh_frame上的代码，多余的部分全部改为nop 这是我改完以后的，主要就是lea r15, qword_2050这个点，我们需要使用相对寻址来计算目标代码的位置，生成opcode的

```python
from pwn import *

context.arch = 'amd64'

code = '''
	lea r15, [rip + 0xec5]
	lea rsi, [rbp - 0x20]
	call r15
'''

for i in list(asm(code, arch='amd64')):
	print(hex(i)[2:].rjust(2, '0'), end = ' ')
print()
```

### analysis: 替换PLT|GOT修复

如果说程序东西不多而且敏感函数就调用那么一两次的话我们也可以通过修改重定位表来修复 先来看源码 这里我们只考虑修复printf而不考虑修复scanf，修scanf参考上文的方案即可 编译 gcc replace_plt.c -o replace_plt -fno-stack-protector -z lazy 修printf，这里我们通过篡改printf为puts来实现，但是源程序里并没有puts，所以需要更改dyn 我们找到printf的dynsym 我们去修改printf为puts 然后patch，再次打开程序的时候可以发现就变成puts了 这里涉及到的其实是一个ret2resolve里的小知识，我们简单提一嘴，就是Libc动态链接的过程其实是依靠函数名的，虽然我们平时看到的PLT GOT等表中都没有包含函数名，但实际上它储存了一些索引，方便动态链接函数通过PLT找到这个函数名，最后再通过去Libc中对比函数名寻找真实的函数地址，因此修改函数名的修复是有效的，玩的花一点我们还可以把free的函数名修改为atoi之类的东西，直接pass掉大部分堆题。。 不过这样其实还是有问题，因为我

```c
#include

int main(){
        char buf[24];
        scanf("%s", buf);
        printf(buf);
        return 0;
}
```

### analysis: 通防

EvilPatcher 这个东西是我在某次比赛中看到的，基本上通杀。。神挡杀神佛挡杀佛，那次比赛吃了大亏，全场貌似就包括我在内的少数几个人不知道这东西，我们就简单给出链接吧 https://github.com/TTY-flag/evilPatcher 自制通防思路 写在前面： 这种方法对于Docker环境不适用，因为需要Docker开启 CAP_SYS_PTRACE 权限，但是这玩意会导致Docker逃逸，不过当然了，如果是纯黑盒的话，想逃还是很难的，360等平台使用的似乎就是Docker的环境，而永信至诚的平台似乎是VM环境，这种方法可以使用 开始吧： 要拼速度的话，慢慢找洞慢慢替换肯定是不行的，所以要提前准备好通防操作，在pwn中，通防肯定就是不让你开shell不让你读文件了，主要就是要关掉open openat execve等系统调用了 这里的我的思路是将注入代码写入eh_frame中，并且劫持程序入口到这个地方来，先执行注入逻辑，将原本的进程作为子进程启动，父进程通过ptrace等函数来监控子进程的行为，如果发现子进程调用了open openat execve等函数，那么就k

```c
#include 
#include 
#include 
#include 
#include 
#include 

void d(){  
    register pid_t child;
    int status;

    struct user_regs_struct regs;

    asm(
        "movq $57, %%rax;"
		"syscall;"
		"movl %%eax,%0":"=r"(child)
    );
    if(child == 0) {
	asm(
	    "movl $101, %eax;"
	    "xorq %rsi, %rsi;"
	    "xorq %rdx, %rdx;"
	    "xorq %r10, %r10;"
	    "xorq %rdi, %rdi;"
 	    "syscall;" //ptrace(PTRACE_TRACEME)
	    "movl $39, %eax;"
	    "syscall;" 
	    "movl %eax, %edi;"
	    "movl $19, %esi;"
	    "movl $62, %eax;"
	    "syscall;"
	);
	//kill(getpid(), 19);
	goto end;
    } else {
	asm(
	    "movl $61, %eax;"
	    "xorq %rdi, %rdi;"
	    "syscall;"	    
	);
	//wait(NULL);
	while(1){
	    asm(
			"movl %0, %%esi"::"r"(child):"%esi"
	    );
	    asm(
			"movl $101, %eax;"
			"movl $24, %edi;"
			"xorq %rdx, %rdx;"
			"xorq %r10, %r10;"
			"syscall;"
	    );		      	//ptrace(PTRACE_SYSCALL, child, NULL, NULL);
	    void *p = (void *)&status;
	    asm(
			"movl %0, %%edi"::"r"(child):"%edi"
	    );
	    asm(
			"movq %0, %%rsi"::"r"(p):"%rsi"		    
	    );
	    asm(
			"xorq %rdx, %rdx;"
			"movl $61, %eax;"
			"syscall;" //waitpid(pid)
	    );
	    void *regs_addr = (void *)&regs;
	    asm(
			"movq %0, %%r10"::"r"(regs_addr):"%r10"
	    );
	    asm(
			"movl %0, %%esi"::"r"(child):"%esi"
	    );
	    asm(
			"movl $12, %edi;"
			"xorq %rdx, %rdx;"
			"movl $101, %eax;"
			"syscall;"		//ptrace(PTRACE_GETREGS)
	    );
	    if((regs.orig_rax >= 56 && regs.orig_rax <= 59 ||
          regs.orig_rax == 231)){
		asm(
		    "movl %0, %%edi"::"r"(child):"%edi"	
		);
		asm(
		    "movl $9, %esi;"
		    "movl $62, %eax;"
		    "syscall;"
		);
		//kill(child, 9);
		break;
		}
	}
	asm(
		"movl $555, %edi;"
		"movl $60, %eax;"
		"syscall;"
	);
	}
end:
return;
}

int main(){
	d();
	//execl("/bin/ls", ".");
	system("ls");
	return 0;
}
```

### analysis: 通防 (command 2)

EvilPatcher 这个东西是我在某次比赛中看到的，基本上通杀。。神挡杀神佛挡杀佛，那次比赛吃了大亏，全场貌似就包括我在内的少数几个人不知道这东西，我们就简单给出链接吧 https://github.com/TTY-flag/evilPatcher 自制通防思路 写在前面： 这种方法对于Docker环境不适用，因为需要Docker开启 CAP_SYS_PTRACE 权限，但是这玩意会导致Docker逃逸，不过当然了，如果是纯黑盒的话，想逃还是很难的，360等平台使用的似乎就是Docker的环境，而永信至诚的平台似乎是VM环境，这种方法可以使用 开始吧： 要拼速度的话，慢慢找洞慢慢替换肯定是不行的，所以要提前准备好通防操作，在pwn中，通防肯定就是不让你开shell不让你读文件了，主要就是要关掉open openat execve等系统调用了 这里的我的思路是将注入代码写入eh_frame中，并且劫持程序入口到这个地方来，先执行注入逻辑，将原本的进程作为子进程启动，父进程通过ptrace等函数来监控子进程的行为，如果发现子进程调用了open openat execve等函数，那么就k

Documented artifact:
57 56 52 51 55 48 89 E5 53 48 83 EC 78 48 C7 C0 
39 00 00 00 0F 05 89 C0 89 C3 85 DB 75 2D B8 65 
00 00 00 48 31 F6 48 31 D2 4D 31 D2 48 31 FF 0F 
05 B8 27 00 00 00 0F 05 89 C7 BE 13 00 00 00 B8 
3E 00 00 00 0F 05 E9 97 00 00 00 B8 3D 00 00 00 
48 31 FF 0F 05 89 DE B8 65 00 00 00 BF 18 00 00 
00 48 31 D2 4D 31 D2 0F 05 48 8D 45 E4 48 89 45 
F0 89 DF 48 8B 45 F0 48 89 C6 48 31 D2 B8 3D 00 
00 00 0F 05 48 8D 85 08 FF FF FF 48 89 45 E8 48 
8B 45 E8 49 89 C2 89 DE BF 0C 00 00 00 48 31 D2 
B8 65 00 00 00 0F 05 48 8B 45 80 48 83 F8 37 76 
0A 48 8B 45 80 48 83 F8 3B 76 0C 48 8B 45 80 48 
3D E7 00 00 00 75 8E 89 DF BE 09 00 00 00 B8 3E 
00 00 00 0F 05 90 BF 2B 02 00 00 B8 3C 00 00 00 
0F 05 90 48 83 C4 78 5B 5D 59 5a 5e 5f

### analysis: 通防 (command 3)

EvilPatcher 这个东西是我在某次比赛中看到的，基本上通杀。。神挡杀神佛挡杀佛，那次比赛吃了大亏，全场貌似就包括我在内的少数几个人不知道这东西，我们就简单给出链接吧 https://github.com/TTY-flag/evilPatcher 自制通防思路 写在前面： 这种方法对于Docker环境不适用，因为需要Docker开启 CAP_SYS_PTRACE 权限，但是这玩意会导致Docker逃逸，不过当然了，如果是纯黑盒的话，想逃还是很难的，360等平台使用的似乎就是Docker的环境，而永信至诚的平台似乎是VM环境，这种方法可以使用 开始吧： 要拼速度的话，慢慢找洞慢慢替换肯定是不行的，所以要提前准备好通防操作，在pwn中，通防肯定就是不让你开shell不让你读文件了，主要就是要关掉open openat execve等系统调用了 这里的我的思路是将注入代码写入eh_frame中，并且劫持程序入口到这个地方来，先执行注入逻辑，将原本的进程作为子进程启动，父进程通过ptrace等函数来监控子进程的行为，如果发现子进程调用了open openat execve等函数，那么就k

Documented artifact:
57 56 52 51 55 48 89 E5 53 48 83 EC 78 48 C7 C0 
39 00 00 00 0F 05 89 C0 89 C3 85 DB 75 2D B8 65 
00 00 00 48 31 F6 48 31 D2 4D 31 D2 48 31 FF 0F 
05 B8 27 00 00 00 0F 05 89 C7 BE 13 00 00 00 B8 
3E 00 00 00 0F 05 E9 B1 00 00 00 B8 3D 00 00 00 
48 31 FF 0F 05 89 DE B8 65 00 00 00 BF 18 00 00 
00 48 31 D2 4D 31 D2 0F 05 48 8D 45 E4 48 89 45 
F0 89 DF 48 8B 45 F0 48 89 C6 48 31 D2 B8 3D 00 
00 00 0F 05 48 8D 85 08 FF FF FF 48 89 45 E8 48 
8B 45 E8 49 89 C2 89 DE BF 0C 00 00 00 48 31 D2 
B8 65 00 00 00 0F 05 48 8B 45 80 48 83 F8 37 76 
0A 48 8B 45 80 48 83 F8 3B 76 26 48 8B 45 80 48 
3D E7 00 00 00 74 1A 48 8B 45 80 48 83 F8 02 74 
10 48 8B 45 80 48 3D 01 01 00 00 0F 85 74 FF FF 
FF 89 DF BE 09 00 00 00 B8 3E 00 00 00 0F 05 90 
BF 2B 02 00 00 B8 3C 00 00 00 0F 05 90 48 83 C4 
78 5B 5D 59 5a 5e 5f

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-awd/awd_pwn.exp.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-awd/awd_pwn.exp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
