# VectorizedMirage

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F07F9E5C2598F84A`
> Repository: XDSEC/miniLCTF_2026
> Original path: OfficialWriteups/reverse/VectorizedMirage/VectorizedMirage.md
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/reverse/VectorizedMirage/VectorizedMirage.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

程序主要分为两个校验阶段，Flag 长度总计为 $6 + 16 + 40 = 62$ 字节（估算）：

## Concept

程序主要分为两个校验阶段，Flag 长度总计为 $6 + 16 + 40 = 62$ 字节（估算）：

## Objective

Reproduce the documented solution for VectorizedMirage and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. 解题脚本 (Python)
- 4. 总结
- 4. 总结 (command 2)

## Tools

python

## Phases

### analysis: 3. 解题脚本 (Python)

Python

```python
import struct

def tea_decrypt(v, k):
    v0, v1 = v[0], v[1]
    delta = 0x9e3779b9
    sum_val = (delta * 32) & 0xFFFFFFFF
    for _ in range(32):
        v1 = (v1 - (((v0 > 5) + k[3]))) & 0xFFFFFFFF
        v0 = (v0 - (((v1 > 5) + k[1]))) & 0xFFFFFFFF
        sum_val = (sum_val - delta) & 0xFFFFFFFF
    return v0, v1

def xxtea_variant_decrypt(v, k):
    # n = 2, delta = 0xB9E1C851
    delta = 0xB9E1C851
    rounds = 32
    sum_val = (rounds * delta) & 0xFFFFFFFF
    
    v0, v1 = v[0], v[1]
    
    for _ in range(rounds):
        e = (sum_val >> 3) & 3
        # 解密顺序与加密相反：先解 p=1(v1)，再解 p=0(v0)
        
        # 解 p = 1
        y = v0
        z = v1
        p = 1
        mx = (((z >> 2 ^ y > 4 ^ z > 2 ^ y > 4 ^ z << 3)) ^ ((sum_val ^ y) + (k[(p & 3) ^ e] ^ z))) & 0xFFFFFFFF
        v0 = (v0 - mx) & 0xFFFFFFFF
        
        sum_val = (sum_val - delta) & 0xFFFFFFFF
        
    return v0, v1

# 数据准备
K = [0x11223344, 0x55667788, 0x99AABBCC, 0xDDEEFF00]

# 1. 还原第一阶段 (TEA)
res1 = [0x5c6c723e, 0xef5298d9, 0x62d93d11, 0x098a4e7f]
part1 = ""
for i in range(0, 4, 2):
    v = tea_decrypt(res1[i:i+2], K)
    part1 += struct.pack("<II", v[0], v[1]).decode()

# 2. 还原第二阶段 (XXTEA VM)
results = [2529833208, 1707418237, 3875301845, 2348577753, 
           3088034044, 1569396279, 1056408561, 4141435365, 
           1008452449, 1778196976]
part2 = ""
for i in range(0, 10, 2):
    v = xxtea_variant_decrypt(results[i:i+2], K)
    part2 += struct.pack("<II", v[0], v[1]).decode()

print(f"Flag: <REDACTED_FLAG>}}")
```

### analysis: 4. 总结

1. 第一阶段是简单的 TEA 算法，用于迷惑选手，让人以为只是普通的逆向，也用于简单的防AI。 2. 第二阶段利用了 Windows 的 VEH 机制。由于 before_main 注册了大量 Handler，当程序执行到 debugbreak() 时，会产生异常并进入这些 Handler 中执行真正的 XXTEA 加密。 3. 注意点：XXTEA 变体中，位移参数被改成了 >>2, >4, >3）均与标准算法不同。 最终 Flag 格式为： 原题

Documented artifact:
<REDACTED_FLAG>

### analysis: 4. 总结 (command 2)

1. 第一阶段是简单的 TEA 算法，用于迷惑选手，让人以为只是普通的逆向，也用于简单的防AI。 2. 第二阶段利用了 Windows 的 VEH 机制。由于 before_main 注册了大量 Handler，当程序执行到 debugbreak() 时，会产生异常并进入这些 Handler 中执行真正的 XXTEA 加密。 3. 注意点：XXTEA 变体中，位移参数被改成了 >>2, >4, >3）均与标准算法不同。 最终 Flag 格式为： 原题

```cpp
#include 
#include 
#include 
#include 
#include 

char input[128];// "<REDACTED_FLAG>";
uint32_t results[] = { 2529833208, 1707418237,
						3875301845, 2348577753,
						3088034044, 1569396279,
						1056408561, 4141435365,
						1008452449, 1778196976 };

size_t offset = 22;
volatile size_t result_offset = 0;

// --- 虚拟机状态 (VM State) ---
std::stack vm_stack;

// 虚拟寄存器
uint32_t R_V0 = 0;   // 明文/密文块 0
uint32_t R_V1 = 0;   // 明文/密文块 1
uint32_t R_SUM = 0;  // 累加器 sum
uint32_t R_Y = 0;    // 临时变量 y
uint32_t R_Z = 0;    // 临时变量 z
uint32_t R_E = 0;    // 临时变量 e

// 密钥 (硬编码)
uint32_t K[4] = { 0x11223344, 0x55667788, 0x99AABBCC, 0xDDEEFF00 };
// 预期正确的密文结果 (举例)
uint32_t EXPECTED_V0 = 0x8A23B1C5;
uint32_t EXPECTED_V1 = 0x3F88E9D0;

volatile bool is_flag_correct = true;

// --- VM 指令集 (VEH Handlers) ---
#define NEXT_INST return EXCEPTION_CONTINUE_SEARCH

// 1. 寄存器交互指令
LONG CALLBACK VmPush_V0(PEXCEPTION_POINTERS p) { vm_stack.push(R_V0); NEXT_INST; }
LONG CALLBACK VmPush_V1(PEXCEPTION_POINTERS p) { vm_stack.push(R_V1); NEXT_INST; }
LONG CALLBACK VmPush_SUM(PEXCEPTION_POINTERS p) { vm_stack.push(R_SUM); NEXT_INST; }
LONG CALLBACK VmPush_Y(PEXCEPTION_POINTERS p) { vm_stack.push(R_Y); NEXT_INST; }
LONG CALLBACK VmPush_Z(PEXCEPTION_POINTERS p) { vm_stack.push(R_Z); NEXT_INST; }
LONG CALLBACK VmPush_E(PEXCEPTION_POINTERS p) { vm_stack.push(R_E); NEXT_INST; }

LONG CALLBACK VmPop_V0(PEXCEPTION_POINTERS p) { R_V0 = vm_stack.top(); vm_stack.pop(); NEXT_INST; }
LONG CALLBACK VmPop_V1(PEXCEPTION_POINTERS p) { R_V1 = vm_stack.top(); vm_stack.pop(); NEXT_INST; }
LONG CALLBACK VmPop_SUM(PEXCEPTION_POINTERS p) { R_SUM = vm_stack.top(); vm_stack.pop(); NEXT_INST; }
LONG CALLBACK VmPop_Y(PEXCEPTION_POINTERS p) { R_Y = vm_stack.top(); vm_stack.pop(); NEXT_INST; }
LONG CALLBACK VmPop_Z(PEXCEPTION_POINTERS p) { R_Z = vm_stack.top(); vm_stack.pop(); NEXT_INST; }
LONG CALLBACK VmPop_E(PEXCEPTION_POINTERS p) { R_E = vm_stack.top(); vm_stack.pop(); NEXT_INST; }

// 2. 常量指令 (为 XXTEA 定制)
LONG CALLBACK VmPush_Delta(PEXCEPTION_POINTERS p) { vm_stack.push(0xB9E1C851); NEXT_INST; }
LONG CALLBACK VmPush_3(PEXCEPTION_POINTERS p) { vm_stack.push(3); NEXT_INST; }
LONG CALLBACK VmPush_1(PEXCEPTION_POINTERS p) { vm_stack.push(1); NEXT_INST; }

// 3. 算术与逻辑指令 (注意出栈顺序：先弹的是右操作数 b，后弹的是 a)
LONG CALLBACK VmAdd(PEXCEPTION_POINTERS p) {
	uint32_t b = vm_stack.top(); vm_stack.pop();
	uint32_t a = vm_stack.top(); vm_stack.pop();
	vm_stack.push(a + b); NEXT_INST;
}
LONG CALLBACK VmNot(PEXCEPTION_POINTERS p) {
	uint32_t a = vm_stack.top(); vm_stack.pop();
	vm_stack.push(~a); NEXT_INST;
}

LONG CALLBACK VmAnd(PEXCEPTION_POINTERS p) {
	uint32_t b = vm_stack.top(); vm_stack.pop();
	uint32_t a = vm_stack.top(); vm_stack.pop();
	vm_stack.push(a & b); NEXT_INST;
}

// 辅助栈指令
LONG CALLBACK VmDup(PEXCEPTION_POINTERS p) {
	vm_stack.push(vm_stack.top()); NEXT_INST;
}

LONG CALLBACK VmSwap(PEXCEPTION_POINTERS p) {
	uint32_t b = vm_stack.top(); vm_stack.pop();
	uint32_t a = vm_stack.top(); vm_stack.pop();
	vm_stack.push(b); vm_stack.push(a); NEXT_INST;
}

// 4. 移位指令 (为绕过传参，直接硬编码 XXTEA 所需的偏移量)
LONG CALLBACK VmShr2(PEXCEPTION_POINTERS p) { uint32_t a = vm_stack.top(); vm_stack.pop(); vm_stack.push(a >> 3); NEXT_INST; }
LONG CALLBACK VmShr3(PEXCEPTION_POINTERS p) { uint32_t a = vm_stack.top(); vm_stack.pop(); vm_stack.push(a >> 4); NEXT_INST; }
LONG CALLBACK VmShr5(PEXCEPTION_POINTERS p) { uint32_t a = vm_stack.top(); vm_stack.pop(); vm_stack.push(a >> 2); NEXT_INST; }
LONG CALLBACK VmShl2(PEXCEPTION_POINTERS p) { uint32_t a = vm_stack.top(); vm_stack.pop(); vm_stack.push(a ContextRecord->Rip += 1;
#else
	p->ContextRecord->Eip += 1;
#endif
	return EXCEPTION_CONTINUE_EXECUTION;
}

// --- 虚拟机"编译器" (将 XXTEA 逻辑组装成 VEH 链) ---

#define EMIT(handler) AddVectoredExceptionHandler(0, handler)

uint32_t R_T1 = 0;
uint32_t R_T2 = 0;

LONG CALLBACK VmPop_T1(PEXCEPTION_POINTERS p) { R_T1 = vm_stack.top(); vm_stack.pop(); NEXT_INST; }
LONG CALLBACK VmPop_T2(PEXCEPTION_POINTERS p) { R_T2 = vm_stack.top(); vm_stack.pop(); NEXT_INST; }
LONG CALLBACK VmPush_T1(PEXCEPTION_POINTERS p) { vm_stack.push(R_T1); NEXT_INST; }
LONG CALLBACK VmPush_T2(PEXCEPTION_POINTERS p) { vm_stack.push(R_T2); NEXT_INST; }
LONG CALLBACK VmXXT_NEXT(PEXCEPTION_POINTERS p) {
	R_V0 = *(uint32_t*)(input + offset);
	R_V1 = *(uint32_t
```

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `OfficialWriteups/reverse/VectorizedMirage/VectorizedMirage.md`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/reverse/VectorizedMirage/VectorizedMirage.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
