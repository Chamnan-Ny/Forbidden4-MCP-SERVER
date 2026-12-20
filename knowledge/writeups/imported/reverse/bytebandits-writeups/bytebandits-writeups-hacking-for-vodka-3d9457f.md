# Hacking for vodka

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2A42AC2149B2B25E`
> Repository: ByteBandits/writeups
> Original path: watevr-2019/rev/hacking-for-vodka/vn-ki/readme.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/watevr-2019/rev/hacking-for-vodka/vn-ki/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Watevr 2019
**Difficulty:** 

## Description

This was a relatively easy chall as you can see with the points. The following is the decompiled check. Our input is checked byte by byte with the flag. (Also there is a ptrace check at the start, and this can be patched out) There are two easy methods I discovered after getting the flag using my method: Bruteforce ltrace the flag out, figuring out the flag byte by byte. Patch the incorrect password jump and provide an incorrect flag, thus getting the whole flag. I spoke with the chall author and this was not the intended solution. They should've statically compiled or used == instead of strcmp. Now onto my solution. If you look at the disassembly, As you can see, the current byte of the fla

## Concept

Reproduce the documented solution for Hacking for vodka and recover the flag.

## Objective

Reproduce the documented solution for Hacking for vodka and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- xor

## Tools

python, ltrace

## Phases

### analysis: Points: 56

This was a relatively easy chall as you can see with the points. The following is the decompiled check. Our input is checked byte by byte with the flag. (Also there is a ptrace check at the start, and this can be patched out) There are two easy methods I discovered after getting the flag using my method: Bruteforce ltrace the flag out, figuring out the flag byte by byte. Patch the incorrect password jump and provide an incorrect flag, thus getting the whole flag. I spoke with the chall author an

```c
while (i < n) {
    local_4c = pass[i]; // input byte
    local_4b = 0;
    local_4a = (byte)i ^ *(byte *)(enc + i); // flag byte
    local_49 = 0;
    (&uStack144)[uVar1 * 0x1ffffffffffffffe] = 0x555555554c1d;
    __n = strcmp(&local_4c,&local_4a,*(undefined *)(&uStack144 + uVar1 * 0x1ffffffffffffffe));
    if (__n != 0) {
      (&uStack144)[uVar1 * 0x1ffffffffffffffe] = 0x555555554c2d;
      puts("Sorry, incorrect password!",*(undefined *)(&uStack144 + uVar1 * 0x1ffffffffffffffe));
                    /* WARNING: Subroutine does not return */
      (&uStack144)[uVar1 * 0x1ffffffffffffffe] = 0x555555554c37;
      exit(0,*(undefined *)(&uStack144 + uVar1 * 0x1ffffffffffffffe));
    }
    i = i + 1;
  }
```

### analysis: Points: 56 (command 2)

This was a relatively easy chall as you can see with the points. The following is the decompiled check. Our input is checked byte by byte with the flag. (Also there is a ptrace check at the start, and this can be patched out) There are two easy methods I discovered after getting the flag using my method: Bruteforce ltrace the flag out, figuring out the flag byte by byte. Patch the incorrect password jump and provide an incorrect flag, thus getting the whole flag. I spoke with the chall author an

```asm
ADD          RAX,param_3
   MOVZX        param_3,byte ptr [RAX]
   MOV          EAX,dword ptr [RBP + i]
   XOR          EAX,param_3
   MOV          byte ptr [RBP + local_4a],AL
```

### analysis: Points: 56 (command 3)

This was a relatively easy chall as you can see with the points. The following is the decompiled check. Our input is checked byte by byte with the flag. (Also there is a ptrace check at the start, and this can be patched out) There are two easy methods I discovered after getting the flag using my method: Bruteforce ltrace the flag out, figuring out the flag byte by byte. Patch the incorrect password jump and provide an incorrect flag, thus getting the whole flag. I spoke with the chall author an

```python
import r2pipe

p = r2pipe.open('./vodka')

# disable aslr, provide a fake flag
p.cmd('dor aslr=no,stdin="AAA"')
# reopen in debug mode
p.cmd('doo')
p.cmd('aa')

res = []
bps = [
    0x555555555304,
    0x555555554c03,
    0x555555554c21
]

for i in bps:
    p.cmd('db '+hex(i))

# when the check for input occurs, circumvent it
p.cmd('dbc 0x555555554c21 dr rip=0x555555554c37')

p.cmd('dc')
# circumvent ptrace check
p.cmd('dr rip=0x555555555312')
p.cmd('dc')

while True:
    rax = p.cmdj('drj')['rax']
    if rax > 255:
        break
    res.append(rax)
    p.cmd('dc')
    p.cmd('dc')

print(res)
print(''.join(chr(i) for i in res))
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `watevr-2019/rev/hacking-for-vodka/vn-ki/readme.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/watevr-2019/rev/hacking-for-vodka/vn-ki/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
