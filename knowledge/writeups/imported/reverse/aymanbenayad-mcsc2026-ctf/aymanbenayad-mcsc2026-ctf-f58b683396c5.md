# seven

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4F18A6819857DC5`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: rev/seven/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/rev/seven/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "" The file seven.zip was provided.

## Concept

Description: "" The file seven.zip was provided.

## Objective

Reproduce the documented solution for seven and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup
- Writeup (command 2)
- Writeup (command 3)

## Tools

file

## Phases

### analysis: Writeup

Reversing the dotnet with dnSpy shows a heavily obfuscated program, DiE detects the obfuscater as ConfuserEx so we clean it using the tool de4dot, revealing that the checkflag logic is passed to a shellcode stored in an array. Then all is left is to reverse the shellcode, it's divided into two main parts, first a transforming section using seven different techniques, then the checking section also using seven different techniques:

```cs
using System;
using System.Reflection;

class DumpData
{
    static void Main()
    {
        Assembly asm = Assembly.LoadFrom("seveninstructionarmy-cleaned.exe");
        Type t = asm.GetType("CheckForm");
        if (t == null)
        {
            Console.WriteLine("Classe introuvable !");
            return;
        }
        
        FieldInfo f = t.GetField("byte_0",
            BindingFlags.Static | BindingFlags.NonPublic);
        
        if (f == null)
        {
            Console.WriteLine("Champ byte_0 introuvable !");
            return;
        }
        
        byte[] data = (byte[])f.GetValue(null);
        if (data == null)
        {
            Console.WriteLine("Le tableau est null.");
            return;
        }
        
        System.IO.File.WriteAllBytes("dump.bin", data);
        Console.WriteLine("Dump terminé");
        Console.WriteLine("Taille du tableau : " + data.Length + " bytes");
    }
}
```

**Expected:** shows a heavily obfuscated program, DiE detects the obfuscater as ConfuserEx so we clean it using the tool de4dot, revealing that the checkflag logic is passed to a shellcode stored in an array.

### analysis: Writeup (command 2)

Reversing the dotnet with dnSpy shows a heavily obfuscated program, DiE detects the obfuscater as ConfuserEx so we clean it using the tool de4dot, revealing that the checkflag logic is passed to a shellcode stored in an array. Then all is left is to reverse the shellcode, it's divided into two main parts, first a transforming section using seven different techniques, then the checking section also using seven different techniques:

```py
from capstone import *
data=open("raw_dump.bin","rb").read()
data=bytearray(data)
for i in range(len(data)):
    b=data[i]^66
    low=b&15
    high=(b>>4)&15
    low=(low+1)&15
    high=(high+1)&15
    data[i]=(high<<4)|low
for j in range(0,len(data)-1,2):
    t=data[j]
    data[j]=data[j+1]
    data[j+1]=t
open("transformeddump.bin","wb").write(data)
md=Cs(CS_ARCH_X86,CS_MODE_32)
asm=""
for x in md.disasm_lite(bytes(data),0):
    if len(x)==3:
        a,b,c=x
        asm+=f"{a:08x}: {b} {c}\n"
    elif len(x)==4:
        a,b,c,d=x
        asm+=f"{a:08x}: {c} {d}\n"
    elif len(x)==5:
        a,b,c,d,e=x
        asm+=f"{a:08x}: {d} {e}\n"
open("transformeddump.asm","w").write(asm)
```

**Expected:** shows a heavily obfuscated program, DiE detects the obfuscater as ConfuserEx so we clean it using the tool de4dot, revealing that the checkflag logic is passed to a shellcode stored in an array.

### analysis: Writeup (command 3)

Reversing the dotnet with dnSpy shows a heavily obfuscated program, DiE detects the obfuscater as ConfuserEx so we clean it using the tool de4dot, revealing that the checkflag logic is passed to a shellcode stored in an array. Then all is left is to reverse the shellcode, it's divided into two main parts, first a transforming section using seven different techniques, then the checking section also using seven different techniques:

```py
import re
import os

def ror(v, n): return ((v >> n) | (v > (8 - n))) & 0xff

def get_imm(line):
    matches = re.findall(r'(0x[0-9a-fA-F]+|\d+)', line)
    return int(matches[-1], 0) if matches else 0

def get_idx_from_line(line):
    if "[ecx]" in line and "+" not in line: return 0
    m = re.search(r'\[ecx\s*\+\s*(0x[0-9a-fA-F]+|\d+)\]', line)
    return int(m.group(1), 0) if m else None

print("[*] Parsing Checks...")
final_state = [0] * 64

if not os.path.exists("transformeddump.asm"):
    print("ERREUR: transformeddump.asm introuvable.")
    exit()

with open("transformeddump.asm", "r") as f:
    lines = [l.strip().split(':', 1)[1].strip() for l in f if ':' in l]

for i in range(64):
    start_idx = -1
    target_reg = ""
    
    for idx, l in enumerate(lines):
        curr_i = get_idx_from_line(l)
        if curr_i == i:
            if "cmp byte" in l:
                final_state[i] = get_imm(l)
                start_idx = -2
                break
            elif "mov" in l:
                m_reg = re.search(r'mov\s+([a-z0-9]+),', l)
                if m_reg:
                    target_reg = m_reg.group(1)
                    start_idx = idx
                    break
    
    if start_idx == -2: continue
    if start_idx == -1: continue

    ops = []
    for l in lines[start_idx+1:]:
        if "jne" in l or "je" in l or "ret" in l: break
        
        if not any(op in l for op in ["add", "sub", "xor", "rol", "ror", "cmp"]):
            continue
            
        if target_reg and target_reg not in l:
            continue
            
        ops.append(l)

    if not ops: continue

    op_types = [l.split()[0] for l in ops]
    
    if len(ops) == 1 and "xor" in ops[0]:
        final_state[i] = get_imm(ops[0])
        
    elif len(ops) == 1 and "sub" in ops[0]:
        final_state[i] = get_imm(ops[0])

    elif "add" in op_types and "sub" in op_types:
        v_add = get_imm(next(l for l in ops if "add" in l))
        v_sub = get_imm(next(l for l in ops if "sub" in l))
        final_state[i] = (v_sub - v_add) & 0xff
        
    elif "rol" in op_types and "xor" in op_types and "ror" in op_types:
        v_xor = get_imm(next(l for l in ops if "xor" in l))
        v_rol = get_imm(next(l for l in ops if "rol" in l))
        final_state[i] = ror(v_xor, v_rol)
    
    elif len(ops) >= 2 and "rol" in ops[0] and "xor" in ops[1]:
        v_rot = get_imm(ops[0])
        v_xor = get_imm(ops[1])
        final_state[i] = ror(v_xor, v_rot)

    elif op_types[-1] == "sub":
        final_state[i] = get_imm(ops[-1])
        
    elif "xor" in op_types:
        final_state[i] = get_imm(next(l for l in ops if "xor" in l))

print("[*] Reversing Mutations...")
data = list(final_state)

if not os.path.exists("transformeddump.asm"):
    print("ERREUR: transformeddump.asm introuvable.")
    exit()

with open("transformeddump.asm", "r") as f:
    mut_lines = [l.strip().split(':', 1)[1].strip() for l in f if ':' in l]

regex_mut = re.compile(r'([a-z]+)\s+(?:byte|ptr|byte ptr)\s*\[ecx(?:\s*\+\s*(0x[0-9a-fA-F]+|\d+))?\](?:\s*,\s*(0x[0-9a-fA-F]+|\d+))?')

for line in reversed(mut_lines):
    m = regex_mut.search(line)
    if not m: continue

    op = m.group(1)
    idx = int(m.group(2), 0) if m.group(2) else 0
    
    raw_val = m.group(3)
    if raw_val:
        val = int(raw_val, 0)
    else:
        val = 1 if op in ["rol", "ror"] else 0

    if op == "add":   data[idx] = (data[idx] - val) & 0xff
    elif op == "sub": data[idx] = (data[idx] + val) & 0xff
    elif op == "xor": data[idx] ^= val
    elif op == "rol": data[idx] = ror(data[idx], val)
    elif op == "ror": data[idx] = rol(data[idx], val)
    elif op == "not": data[idx] ^= 0xff
    elif op == "neg": data[idx] = (-data[idx]) & 0xff

print("-" * 40)
print(f"FLAG: {bytearray(data).decode(errors='replace')}")
print("-" * 40)
```

**Expected:** shows a heavily obfuscated program, DiE detects the obfuscater as ConfuserEx so we clean it using the tool de4dot, revealing that the checkflag logic is passed to a shellcode stored in an array.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `rev/seven/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/rev/seven/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
