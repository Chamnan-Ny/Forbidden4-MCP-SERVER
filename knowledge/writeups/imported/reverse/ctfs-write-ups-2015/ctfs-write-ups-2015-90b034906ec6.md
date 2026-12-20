# Cyber Security Challenge 2015: Crackme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4A3A9EA25C690334`
> Repository: ctfs/write-ups-2015
> Original path: cyber-security-challenge-2015/reverse-engineering/crackme/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/reverse-engineering/crackme/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Cyber Security Challenge 2015
**Difficulty:** 

## Description

Category: Reverse Engineering Points: 120 Description: We found this binary, but we lost the password. Please retrieve it for us. Crackme

## Concept

Category: Reverse Engineering Points: 120 Description: We found this binary, but we lost the password. Please retrieve it for us. Crackme

## Objective

Reproduce the documented solution for Cyber Security Challenge 2015: Crackme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, gdb

## Phases

### analysis: Write-up

_By haxelion on _._ As with any crackme, you have to provide a password in order to obtain the flag. If you start reverse engineering the crackme you will quickly understand that the password checking function is far from trivial and that the flag is generated from that password. The only way to obtain the flag is to reverse the password checking algorithm. Instead of spending a lot of precious time on reversing all that assembly code, I decided to try instrumentation based techniques. Unfortuna

```c
#include 

// Function pointer of the check functions
unsigned int (*f[]) (unsigned int) = {0x400aaf, 0x400ae1, 0x400b2d, 0x400c21,
                                   0x400ca3, 0x400cb6, 0x400ce2, 0x400e53,
                                   0x400d07, 0x400d2c, 0x400dc1, 0x400cb6};

// The number of bits checked by each function
int bits[] = {4,7,24,31,4,10,15,7,12,27,13,6};

// Declare an init function for our preloaded library
void __attribute__((constructor)) init()
{
    unsigned int i, j;
    for(i = 0; i < 12; i++)
    {
        // compute the maximum value for the bruteforce of each function
        unsigned int limit = 1 << (bits[i]);
        printf("Bruteforcing sub_%x (limit = %u): \n", f[i], limit);
        for(j = 0; j < limit; j++)
        {
            // Call the function and check the output
            if(f[i](j) == 1)
            {
                printf("%u\n", j);
            }
        }
    }
}
```

### analysis: Write-up (command 2)

_By haxelion on _._ As with any crackme, you have to provide a password in order to obtain the flag. If you start reverse engineering the crackme you will quickly understand that the password checking function is far from trivial and that the flag is generated from that password. The only way to obtain the flag is to reverse the password checking algorithm. Instead of spending a lot of precious time on reversing all that assembly code, I decided to try instrumentation based techniques. Unfortuna

```bash
gcc -o bruteforce.so -shared -fpic bruteforce.c
// Lots of GCC warnings reminding us of how dirty this is

LD_PRELOAD=./bruteforce.so ./Crackme
Bruteforcing sub_400aaf (limit = 16):
10
Bruteforcing sub_400ae1 (limit = 128):
103
Bruteforcing sub_400b2d (limit = 16777216):
805098
Bruteforcing sub_400c21 (limit = 2147483648):
0
13
3341
150797
12995853
717638925
1791380749
Bruteforcing sub_400ca3 (limit = 16):
9
Bruteforcing sub_400cb6 (limit = 1024):
0
1
5
21
85
341
Bruteforcing sub_400ce2 (limit = 32768):
24903
Bruteforcing sub_400e53 (limit = 128):
96
Bruteforcing sub_400d07 (limit = 4096):
3336
Bruteforcing sub_400d2c (limit = 134217728):
0
94148244
Bruteforcing sub_400dc1 (limit = 8192):
882
Bruteforcing sub_400cb6 (limit = 64):
0
1
5
21
```

### analysis: Write-up (command 3)

_By haxelion on _._ As with any crackme, you have to provide a password in order to obtain the flag. If you start reverse engineering the crackme you will quickly understand that the password checking function is far from trivial and that the flag is generated from that password. The only way to obtain the flag is to reverse the password checking algorithm. Instead of spending a lot of precious time on reversing all that assembly code, I decided to try instrumentation based techniques. Unfortuna

```python
#!/usr/bin/python2

# Value obtained from the in memory bruteforce
v = [10,103,805098, 1791380749, 9, 341,  24903, 96,3336, 94148244, 882, 21]
# Number of bit each value should be coded on
b = [ 4,  7,    24,         31, 4,  10,     15,  7,  12,       27,  13,  6]

out = ''
flag = ''
for i in range(len(v)):
    # write a binary string, reverse the order of bits
    out += ('{:0' + str(b[i]) + 'b}').format(v[i])[::-1]
# reverse the final output
out = out[::-1]

# convert each byte into a character
for i in range(0, len(out), 8):
    print('{} {}'.format(out[i:i+8], chr(int(out[i:i+8],2))))
    flag += chr(int(out[i:i+8],2))
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `cyber-security-challenge-2015/reverse-engineering/crackme/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/reverse-engineering/crackme/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
