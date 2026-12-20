# CRAPSemu

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1964AFCBC6B33B92`
> Repository: nobodyisnobody/write-ups
> Original path: THC.CTF.2021/CRAPSemu/README.md
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/THC.CTF.2021/CRAPSemu/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** THC.CTF.2021
**Difficulty:** 

## Description

Here is a 3 solutions (choose your preferred one) write-up for CRAPSemu challenge My teammate Shir0 start reversing Crapsemu, I joined him because the end of the ctf was soon.. and time was running.... first we start studying the disassembly of the CRAPS program well a bit ugly I know :) Reading this disassembly, we guess the program was outputting 'password: ', reading input, comparing to a static data transformed in a way or another, maybe xor? and if password is correct it outputs 'Congratulations...' but there were some instruction unknown, so I start reversing the first one with Ghidra. 0x48: Unknown: 0x82184001 it was this function, which is basically an xor, between to registers stored in a third destination register or in the assembly output I first launch a angr script to try to find an input that will print the 'Congratulations' string.. but as it was a bit slow, I forget it ru

## Concept

Here is a 3 solutions (choose your preferred one) write-up for CRAPSemu challenge My teammate Shir0 start reversing Crapsemu, I joined him because the end of the ctf was soon.. and time was running.... first we start studying the disassembly of the CRAPS program well a bit ugly I know :) Reading this disassembly, we guess the program was outputting 'password: ', reading input, comparing to a static data transformed in a way or another, maybe xor? and if password is correct it outputs 'Congratulations...' but there were some instruction unknown, so I start reversing the first one with Ghidra. 0x48: Unknown: 0x82184001 it was this function, which is basically an xor, between to registers stored in a third destination register or in the assembly output I first launch a angr script to try to find an input that will print the 'Congratulations' string.. but as it was a bit slow, I forget it ru

## Objective

Reproduce the documented solution for CRAPSemu and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, gdb, ghidra, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
0x0:    add r29 = r0, 0x200
0x4:    mov r0 = 0x20 // probably just a raw data -> b' \x00\x00\x01'
0x8:    orcc r1 = r1, 0x3a
0xc:    sub r29 = r29, 0x1
0x10:    st r1 = r29, r0
0x14:    "b'ord\x01'"
0x18:    orcc r1 = r1, 0x77
0x1c:    sub r29 = r29, 0x1
0x20:    st r1 = r29, r0
0x24:    "b'ass\x01'"
0x28:    orcc r1 = r1, 0x50
0x2c:    sub r29 = r29, 0x1
0x30:    st r1 = r29, r0
0x34:    add r1 = r0, 0x1
0x38:    orcc r2 = r1, r0
0x3c:    orcc r3 = r29, r0
0x40:    add r4 = r0, 0xa
0x44:    syscall
0x48:    Unknown: 0x82184001
0x4c:    orcc r2 = r1, r0
0x50:    add r3 = r0, 0x100
0x54:    add r4 = r0, 0x18
0x58:    syscall
0x5c:    add r29 = r0, 0x200
0x60:    mov r0 = 0x321695 // probably just a raw data -> b'\x95\x162\x01'
0x64:    orcc r1 = r1, 0x3e
0x68:    sub r29 = r29, 0x1
0x6c:    st r1 = r29, r0
0x70:    mov r0 = 0x2740af // probably just a raw data -> b"\xaf@'\x01"
0x74:    orcc r1 = r1, 0x39
0x78:    sub r29 = r29, 0x1
0x7c:    st r1 = r29, r0
0x80:    "b'\xc5hw\x01'"
0x84:    orcc r1 = r1, 0x3c
0x88:    sub r29 = r29, 0x1
0x8c:    st r1 = r29, r0
0x90:    "b'\xc1jL\x01'"
0x94:    orcc r1 = r1, 0x20
0x98:    sub r29 = r29, 0x1
0x9c:    st r1 = r29, r0
0xa0:    mov r0 =

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import sys
sys.path.append("..")

from qiling import Qiling
from qiling.const import QL_VERBOSE

buff = b''
def xor_func(ql):
  global buff
  if (ql.reg.ecx):
    buff += ql.reg.ecx.to_bytes(4,'little')
    print('FLAG: '+buff.decode('UTF-8'))

if __name__ == "__main__":
    ql = Qiling(["./crapsemu"], "rootfs/x8664_linux", verbose=QL_VERBOSE.OFF, stdin="pipo")
    ql.hook_address(xor_func, 0x555555555cbe)
    ql.run()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import angr
import claripy

def main():
    
    for i in range(16, 28):
        base_addr=0x400000
        input_len = i

        proj = angr.Project('./crapsemu', main_opts={'base_addr': base_addr})

        flag_chars = [claripy.BVS('flag_%i' % i, 8) for i in range(input_len)]
        flag = claripy.Concat( *flag_chars + [claripy.BVV(b'\n')]) # Add \n for scanf() to accept the input

        st = proj.factory.full_init_state(
            args='./crapsemu',
            stdin=flag, 
            add_options=angr.options.unicorn
        )

        for byte in flag_chars:
            st.solver.add(byte >= b"\x20")
            st.solver.add(byte <= b"\x7e")

        sm = proj.factory.simulation_manager(st)
        sm.run()

        y = []
        for x in sm.deadended:
            if b'Congratulations' in x.posix.dumps(1):
                y.append(x)

        for s in y:
            flag = ''.join([chr(s.solver.eval(k)) for k in flag_chars])
            print("Flag: %s" % flag)

if __name__ == '__main__':
    main()
```

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `THC.CTF.2021/CRAPSemu/README.md`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/THC.CTF.2021/CRAPSemu/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
