# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2507AC993EA23BCA`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: reversing/[Hard] Heart Protector/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Hard]%20Heart%20Protector/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Heart Protector ​ 14th March 2025 ​ Prepared By: rasti ​ Challenge Author: rasti ​ Difficulty: Hard ​ Classification: Official

## Concept

Heart Protector ​ 14th March 2025 ​ Prepared By: rasti ​ Challenge Author: rasti ​ Difficulty: Hard ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Familiar with virtual machine obfuscation
- Know how to use reverse engineering tools such as Ghidra
- Familiar with reading decompiled code
- Good knowledge of the assembly language
- Know about popular packers such as UPX

## Tools

python, pwntools, strings, file, john, ghidra

## Phases

### analysis: Analyzing the virtual machine

At this point, it is safe to assume that code.bin is somehow used for validating the key. Indeed, we find the call to readFile inside checkKey which most likely reads code.bin. Of course, one can double-check all of this information using a debugger. This writeup showcases a static analysis approach. Last but not least, this function calls runVM from the vm.nim module. Virtual machines are used as an obfuscation technique. Usually, a custom CPU instruction set and a custom assembly-like code is

```python
from pwn import u8, u16, u32
from hashlib import sha256
import os

def ror(a, r):
    return 0xffffffff & ((a >> r) | (a << (32-r)))

def rol(a, r):
	return ror(a, 32-r)

code = open('code.bin', 'rb').read()

DEBUG = False

PC = 5	# skip "MLKR." header
finish = False
MEM_SIZE = 128
MP = 0
REGS_NUM = 7

memory = [0 for _ in range(MEM_SIZE)]
regs = [0 for _ in range(REGS_NUM)]
RET_ADDRESS_STACK = []
flags = {
    'zf': 0,    # zero flag
    'sf': 0,    # sign flag
    'cf': 0,    # carry flag
    'tf': 0     # trap flag
}

while not finish:
    opcode = code[PC]

    if DEBUG:
        print(f'PC @ <REDACTED_FLAG>')
        print(f'[OP={opcode}]')
    
    if opcode == 0:
        # store
        arg1 = code[PC+1]
        memory[MP] = regs[arg1]
        MP += 1
        if DEBUG:
            print(f'store R{arg1}')
        PC += 2

    elif opcode == 1:
        # load
        arg1 = code[PC+1]
        arg2 = code[PC+2]
        regs[arg1] = memory[regs[arg2]]
        if DEBUG:
            print(f'load R{arg1},M[R{arg2}]')
        PC += 3

    elif opcode == 2:
        # inc
        arg1 = code[PC+1]
        regs[arg1] += 1
        if DEBUG:
            print(f'inc R{arg1}')
        PC += 2

    elif opcode == 3:
        # dec
        arg1 = code[PC+1]
        regs[arg1] -= 1
        if DEBUG:
            print(f'dec R{arg1}')
        PC += 2

    elif opcode == 4:
        # add
        arg1 = code[PC+1]
        arg2 = code[PC+2]
        regs[arg1] = (regs[arg1] + regs[arg2]) & 0xffffffff
        if DEBUG:
            print(f'add R{arg1},R{arg2}')
        PC += 3
```

**Expected:** showcases a static analysis approach.

### analysis: Analyzing the virtual machine (command 2)

At this point, it is safe to assume that code.bin is somehow used for validating the key. Indeed, we find the call to readFile inside checkKey which most likely reads code.bin. Of course, one can double-check all of this information using a debugger. This writeup showcases a static analysis approach. Last but not least, this function calls runVM from the vm.nim module. Virtual machines are used as an obfuscation technique. Usually, a custom CPU instruction set and a custom assembly-like code is

```python
def fnv1(data):
    val = 0x811c9dc5
    for c in data:
        val = ((0x1000193 * val) ^ c) & 0xffffffff
    return val
```

**Expected:** showcases a static analysis approach.

### analysis: Analyzing the virtual machine (command 3)

At this point, it is safe to assume that code.bin is somehow used for validating the key. Indeed, we find the call to readFile inside checkKey which most likely reads code.bin. Of course, one can double-check all of this information using a debugger. This writeup showcases a static analysis approach. Last but not least, this function calls runVM from the vm.nim module. Virtual machines are used as an obfuscation technique. Usually, a custom CPU instruction set and a custom assembly-like code is

```python
def add_ror13(data):
		val = 0
		for i in data:
				val += i
				val = ror(val, 0xd)
		return val
```

**Expected:** showcases a static analysis approach.

### exploitation: Decrypting the encrypted image

Having figured out the key, what is left is to decrypt the image heart.png.malakar. Back to the main method, after the call to checkKey, there is the following code. In line 171, readFile is used to read the raw bytes of our second argument, which is the file to be encrypted (in our case heart.png). In line 182, encryptImage is called which is responsible for encrypting the provided image. The cipher that encrypts the image is AES-128. What is left is figure out the encryption mode. Let us inspe

Documented artifact:
rev_heart_protector$ xxd heart.png.malakar

000b2e00: 0066 d3e3 b7d0 4fc8 e5aa ce3b 1ae1 c0f8  .f....O....;....
000b2e10: 8087 ad08 ecc0 fd7d 0035 5182 1d96 95d1  .......}.5Q.....
000b2e20: a9c6 6deb 3759 6d5f 6230 eeba e816 f63a  ..m.7Ym_b0.....:
000b2e30: c47d 44df c02f 7e08 f2ca eebf 29b6 0912  .}D../~.....)...
000b2e40: 13c2 3f07 616f a098 0914 47ba 453d 63ac  ..?.ao....G.E=c.
000b2e50: 9016 f522 06d9 efd8 b2c9 0ea6 0406 74af  ..."..........t.
000b2e60: 2ce1 0778 82c9 4020 9e4a ce48 2d09 c6b4  ,..x..@ .J.H-...
000b2e70: fecc d8ba 9ba7 0121 30d8 e889 3ab6 0c74  .......!0...:..t
000b2e80: 6f0f a211 e64a 46d4 5cca 656c 62a3 7bdc  o....JF.\.elb.{.
000b2e90: 05fe 03ac 07b0 c5d3 ccb1 e6f5 f9dc 0d67  ...............g
000b2ea0: 29e4 fbfb 29cc f832 d504 0e98 3bf5 2791  )...)..2....;.'.
000b2eb0: b4

### exploitation: Decrypting the encrypted image (command 2)

Having figured out the key, what is left is to decrypt the image heart.png.malakar. Back to the main method, after the call to checkKey, there is the following code. In line 171, readFile is used to read the raw bytes of our second argument, which is the file to be encrypted (in our case heart.png). In line 182, encryptImage is called which is responsible for encrypting the provided image. The cipher that encrypts the image is AES-128. What is left is figure out the encryption mode. Let us inspe

```nim
import nimcrypto

proc toBytes(s: string): seq[byte] =
    return @(s.toOpenArrayByte(0, s.high))

let key = toBytes("")
let AAD = toBytes("...")

let encFileDataRaw = toBytes(readFile("heart.png.malakar"))

var IV = encFileDataRaw[0 .. 9]

var decryptContext: GCM[aes128]
decryptContext.init(key, IV, AAD)

var plainText = newSeq[byte](len(encFileDataRaw)-10)

decryptContext.decrypt(encFileDataRaw[10 .. ^1], plaintext)

let Header: array[4, byte] = [137'u8, 80'u8, 78'u8, 71'u8]

if plaintext[0 .. 3] == Header:
    writeFile("heart.png", plaintext)
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `reversing/[Hard] Heart Protector/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Hard]%20Heart%20Protector/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
