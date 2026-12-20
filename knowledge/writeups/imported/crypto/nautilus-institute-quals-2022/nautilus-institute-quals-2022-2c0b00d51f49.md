# Crypto Chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB08D48312698CC9`
> Repository: Nautilus-Institute/quals-2022
> Original path: cryptochall/README.md
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/cryptochall/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Quals 2022
**Difficulty:** 

## Description

Given: x86-64 stripped (and fno-rtti) C++ binary. Compiled without optimizations. High Level Summary: The bug is a type confusion: the C++ smart pointer, shared_ptr, which does reference counting, doesn't increment the reference count when it's passed by reference to a C++ lambda. If that closure persists after the last reference to the shared_ptr is decremented, its memory will be freed which, if abused correctly, can result in a type confusion. But you're very constrained in how you can read from and write to that freed memory. You have to reverse engineer RSA operations to leak an VTable address and then find a valid public exponent for an RSA key that will calculate a modular inverse equ

## Concept

Given: x86-64 stripped (and fno-rtti) C++ binary. Compiled without optimizations. High Level Summary: The bug is a type confusion: the C++ smart pointer, shared_ptr, which does reference counting, doesn't increment the reference count when it's passed by reference to a C++ lambda. If that closure persists after the last reference to the shared_ptr is decremented, its memory will be freed which, if abused correctly, can result in a type confusion. But you're very constrained in how you can read from and write to that freed memory. You have to reverse engineer RSA operations to leak an VTable address and then find a valid public exponent for an RSA key that will calculate a modular inverse equ

## Objective

Reproduce the documented solution for Crypto Chall and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Bug
- Exploit

## Tools

socat, python, pwntools, file, docker, sage

## Phases

### analysis: Bug

p and q are passed by reference to the lambda and their ref pointers are not incremented. When p and q go out of scope in main, their heap pointers are freed even though references to the p and q shared_ptr stack objects remains. As long as those don't get clobbered, the heap pointers will remain and the chunks pointed to will be popped off the tcache freed list when new chunks are allocated. totient_ is called if you use the same key to decrypt 10 times. This is what the source code looked like

```cpp
unsigned int RSA::createKey(shared_ptr e, shared_ptr p, shared_ptr q){
    ...
    totient_ =  [&](shared_ptr ee) {
              *p -= 1;
              *q -= 1;
              BigInt euler = (*p)*(*q);
              BigInt tmp;
              while (*q != 0) {
                tmp = *q;
                *q = *p % *q;
                *p = tmp;
              }
              *p = euler / *p;
              *p = inv(*ee, *p);
              return *p;
        };
    ...
 }
```

### exploitation: Exploit

1. Allocate RSA obj 2. Allocate MES obj -> p This is the same size as a BigInt obj, has VTable pointer at top, followed by a b64 symbol lookup char[] and followed by a very helpful value of 0x16 which wil be interpreted by BigInt as the number of digits 3. Allocate a ROT14 obj -> BigInt(14) -> q ROT14 chunk is smaller than BigInt but contains a BigInt object of value 14, which goes in q. 4. Decrypt 10 times, which allows you to call totient_ function: 6. Use MES vtable address to find address of

Documented artifact:
p = 0x48474645444342410000 
    q = 0xd
    d = e ^ (-1) mod λ(p - 1, q - 1)
    d is returned

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `cryptochall/README.md`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/cryptochall/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
