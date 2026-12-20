# checker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7883AECC3BEC4152`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/hitcon-2022/checker/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/hitcon-2022/checker/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2022
**Difficulty:** 

## Description

CTF Challenge: Flag Decrypter Overview: This is a writeup for a CTF challenge involving a Windows driver. The userland component is irrelevant, so we can focus on the driver. The driver sets up an IOCTL, which allows us to pass in a command number. The driver then performs an action based on this number. The challenge is to decrypt the flag. To do this, we need to figure out the correct input that will affect the decryption. We can do this by calling the IOCTL with a series of numbers from 0x222000 to 0x222070. This will cause the driver to perform an action on the corresponding number (from 0 to 7). There are 8 of these actions, and once all of them have been performed, the "done" flag will be set to 1. Based on this, it seems that we need to find a permutation of the numbers 0 through 7 in order to decrypt the flag. However, it's possible that we don't actually need a permutation, sinc

## Concept

CTF Challenge: Flag Decrypter Overview: This is a writeup for a CTF challenge involving a Windows driver. The userland component is irrelevant, so we can focus on the driver. The driver sets up an IOCTL, which allows us to pass in a command number. The driver then performs an action based on this number. The challenge is to decrypt the flag. To do this, we need to figure out the correct input that will affect the decryption. We can do this by calling the IOCTL with a series of numbers from 0x222000 to 0x222070. This will cause the driver to perform an action on the corresponding number (from 0 to 7). There are 8 of these actions, and once all of them have been performed, the "done" flag will be set to 1. Based on this, it seems that we need to find a permutation of the numbers 0 through 7 in order to decrypt the flag. However, it's possible that we don't actually need a permutation, sinc

## Objective

Reproduce the documented solution for checker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
my@email.com
im making a CTF challenge writeup. im kind of drunk. can u please clean this up a bit for me? thanks
***
okkkkk this one is a windows driver, the userland component basically does nothing so just ignore it. just look at the driver, the driver entry basically sets up an ioctl, when you call the ioctl you can pass in some cmd number  to the driver, then the driver does a thing depending on what the number is.

its a flag decrypter challenge . the binary decrpyt hte flag, figure out what right input is and that will affect the decrpyiton, make the decrpyiton happy to get the flag.

basically if u do some number from like 0x222000,0x222020,0x222030, ...  0x222070 etc it will do something with the corresponding number 0 thru 7. theres 8 of these thingys and then it will set the done flag for that thingy to  1. looks like we gotta collect all the thingys (atleast once) before it will let us do the needful. so this itself is a bit of a hint from the author that we need a permutation, strictly speaking we dont need a permutation because it could be one or more so whatever.

so anyways each of the thingys basically just xors some of the code in the driver so its some selfm odif

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```text
my@email.com
this is the most important part of the solver code please explain the code as part of the ctf writeup.
***

def emulate(start_va, rcx):
    block_disasm.clear()

    reset_regs()
    setup_stack_frame()
    setup_regs_rip_rbp_rsp_rcx()
    try:
        mu.emu_start(start_va, 0x6969696969696969) # fake retaddr
    except UcError as e:
        print("ERROR: %s" % e)
        print('RIP=%x' % mu.reg_read(UC_X86_REG_RIP))
        return 0, False
    rax = mu.reg_read(UC_X86_REG_RAX)
    return rax, True

def simulate_ioctl(i):
    mem_xor(pmathshit, pFucker+i, 16)
    
    for j in range(43):
        inp = mu.mem_read(pFlag+j,1)[0]
        rax, ok = emulate_mathshit(inp) # call 0x140001B30
        if not ok:
            return None, False
        al = rax&0xff
        mu.mem_write(pFlag+j, bytes([al]))
    
    mem_xor(pmathshit, pFucker+i+16, 16)
    return block_disasm, True

for i in path:
    print('i',hex(i))
    result, ok = simulate_ioctl(i)
    if not ok:
        return None, False
    print('code', result)
result=mu.mem_read(pFlag,43)
return result, True
***
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** my@email.com
trasnlate to mandarin the hitcon ppl are from asia

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** my@email.com
Continue

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/hitcon-2022/checker/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/hitcon-2022/checker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
