# Junkyard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10AD64B46FD0BADB`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/insomnihack-teaser-2019/junkyard/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/insomnihack-teaser-2019/junkyard/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** 2019
**Difficulty:** 

## Description

Public 2019 write-up for Junkyard.

## Concept

Reproduce the documented solution for Junkyard and recover the flag.

## Objective

Reproduce the documented solution for Junkyard and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, gdb

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
void __fastcall __noreturn main(int argc, char **argv, char **envp)
{
  char s; // [rsp+40h] [rbp-810h]

  if ( argc != 3 )
    print_result(8u, 0xFFFFFFFF);
  if ( !checkArg(argv[1]) )                     // 0x10 > 64) >> 2)
           - (number >> 63);                    // signed division by 10
    ++numberOfDigits;
  }
  numbera = v19;
  while ( numbera && numberOfDigits > 64) >> 2)
           - (numbera >> 63));                  // signed modulo by 10
    numbera = ((signed __int64)((unsigned __int128)(0x6666666666666
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def genkey(hash): # 914243DECEBJaaaa
    out = str(hash)
    while hash:
        out += str('ABCDEFGHIJKLMNOPQRS'[hash%10])
        hash/=10
    out += 'a'*(16-len(out))
    return out

for n in range(10000, 10000000):
    if str(n)[2] == '7' and str(n)[3] == '0':
        key = genkey(stupid)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        plain = cipher.decrypt(ciphertext)
        if plain.startswith('INS{'):
            print plain
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/insomnihack-teaser-2019/junkyard/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/insomnihack-teaser-2019/junkyard/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
