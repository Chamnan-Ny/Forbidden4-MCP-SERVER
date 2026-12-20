# kvm (rev-500)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDA582BB664F7DD9`
> Repository: ByteBandits/writeups
> Original path: csaw-quals-2018/reverse/kvm/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/csaw-quals-2018/reverse/kvm/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CSAW Quals 2018
**Difficulty:** 

## Description

This is where the challenge starts. First basic block comes to an abrupt hlt Looking at the function that starts the VM with KVM_RUN, there's a handler to handle IO and check when machine halts; Based on what rax\eax contains rip is updated to new value in the vm according to This opens up a lot of code to analyze with similar mov eax, const; hlt pattern. I use a little r2 and dot to generate this file to look at the code easily. Now we can ignore hlt and consider this as one function with the following pseudocode This is basically like a dfs search for the byte provided. Based on where the byte is found in the tree write_bit is called with 1\0 which writes the bit to 0x1320. 0x1320 is used

## Concept

Reproduce the documented solution for kvm (rev-500) and recover the flag.

## Objective

Reproduce the documented solution for kvm (rev-500) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- process_byte
- process_byte (command 2)
- process_byte (command 3)

## Tools

python, file, radare2

## Phases

### analysis: process_byte

This is where the challenge starts. First basic block comes to an abrupt hlt Looking at the function that starts the VM with KVM_RUN, there's a handler to handle IO and check when machine halts; Based on what rax\eax contains rip is updated to new value in the vm according to This opens up a lot of code to analyze with similar mov eax, const; hlt pattern. I use a little r2 and dot to generate this file to look at the code easily. Now we can ignore hlt and consider this as one function with the f

```c
if ( ioctl(*(_DWORD *)a2, 0x8090AE81uLL, &v7) = dword_202170 )
    {
      fwrite("Error - bug the organizer\n", 1uLL, 0x1AuLL, stderr);
      exit(1);
    }
    if ( LODWORD(qword_2020A0[2 * i]) == a1 )
      break;
  }
  v1 = &qword_2020A0[2 * i];
  result = *v1;
  v2 = v1[1];
  return (unsigned int)result;
}
```

### analysis: process_byte (command 2)

This is where the challenge starts. First basic block comes to an abrupt hlt Looking at the function that starts the VM with KVM_RUN, there's a handler to handle IO and check when machine halts; Based on what rax\eax contains rip is updated to new value in the vm according to This opens up a lot of code to analyze with similar mov eax, const; hlt pattern. I use a little r2 and dot to generate this file to look at the code easily. Now we can ignore hlt and consider this as one function with the f

```python
{
    0xC50B6060: 0x454
    0x9D1FE433: 0x3ED
    0x54A15B03: 0x376
    0x8F6E2804: 0x422
    0x8AEEF509: 0x389
    0x3493310D: 0x32C
    0x59C33D0F: 0x3E1
    0x968630D0: 0x400
    0xEF5BDD13: 0x435
    0x64D8A529: 0x3B8
    0x5F291A64: 0x441
    0x05DE72DD: 0x347
    0xFC2FF49F: 0x3CE
    }
```

### analysis: process_byte (command 3)

This is where the challenge starts. First basic block comes to an abrupt hlt Looking at the function that starts the VM with KVM_RUN, there's a handler to handle IO and check when machine halts; Based on what rax\eax contains rip is updated to new value in the vm according to This opens up a lot of code to analyze with similar mov eax, const; hlt pattern. I use a little r2 and dot to generate this file to look at the code easily. Now we can ignore hlt and consider this as one function with the f

```python
def process_byte(byte, idx):
    c = some_arr[idx]
    if c == 0xff:
        t = process_byte(byte, idx+8)
        if t == 1:
            write_bit(0)
            return 1
        else:
            t = process_byte(byte, idx+0x10)
            if t == 1:
                write_bit(1)
                return 1
    else:
        if byte == c:
            return 1
        else:
            return 0
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `csaw-quals-2018/reverse/kvm/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/csaw-quals-2018/reverse/kvm/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
