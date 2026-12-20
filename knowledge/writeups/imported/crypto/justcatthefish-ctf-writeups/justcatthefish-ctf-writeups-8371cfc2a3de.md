# Secret

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ABE92C2B85774BC0`
> Repository: justcatthefish/ctf-writeups
> Original path: 2023-08-18-CCCampCTF/FusEd/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-08-18-CCCampCTF/FusEd/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2023 08 18 CCCampCTF
**Difficulty:** medium

## Description

Category: Crypto Difficulty: Medium Author: Nevsor First Blood: justCatTheFish Solved By: justCatTheFish Programming microcontrollers is too complicated. How about an (emulated) MCU that can directly execute Python code? Challenge Files: FusEd.zip

## Concept

I skimmed through Dockerfile and python_svc and didn't Find anything of special interest.

## Objective

Reproduce the documented solution for Secret and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Python Code
- Solution
- Testing the idea
- Testing the idea (command 2)

## Tools

python, pwntools, docker

## Phases

### analysis: Python Code

You should read through main.py and mcu.py to understand the challenge. In main.py we can see available interactions. We can create new MCU (MicroController Unit, not Marvel Cinematic Universe, sorry), flash or dump memory, and run MCU. Implementation of those operations is in mcu.py. MCU has three memory segments. DYNAMIC_DATA_SEGMENT will be of no use for the challenge, so I just skip it going onwards. PROGRAM_INSTRUCTION_SEGMENT is a Flash memory and STATIC_DATA_SEGMENT is PROM memory. The di

**Expected:** Their value: 1001110010010100
Our value:   1001100001100100
...
Their value: 1001110010010100
Our value:   1101111111111110

### exploitation: Solution

My idea was to set y value of public key to some value which would make it possible to calculate signature. And, as mentioned earlier, this value has to have lots of bits equal to 1. The first great candidate is the value of $q$. This is the modulus used in the equation so $q == 0$, and $0$ is very sus value. And it has lots of ones in binary representation as we needed.

Documented artifact:
>>> (2**255-19).to_bytes(32, 'little')
b'\xed\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\x7f'

### analysis: Testing the idea

We need to check what happens if we seed public key to this value. For this we need to write some C code and compile it. The fast & easy solution for me was to modify test.c and compile with make (Makefile needs to be fixed, left as an exercise for the reader). Skipping some of my intermediate experiments, and a bit of pain of writing C code, here's the code I wrote: The message for which signature is being verified is "abcd". Compile and run: WUT???!? OK, I just try with $y = q+1$ instead of $y

```c
#include 
#include 
#include 
#include 
#include 
#include "crypto_sign.h"
#include "sha512.h"
#include "ge25519.h"

static void get_hram(unsigned char *hram, const unsigned char *sm, const unsigned char *pk, unsigned char *playground, unsigned long long smlen)
{
	unsigned long long i;

	for (i =  0;i < 32;++i)    playground[i] = sm[i];
	for (i = 32;i < 64;++i)    playground[i] = pk[i-32];
	for (i = 64;i < smlen;++i) playground[i] = sm[i];

	crypto_hash_sha512(hram,playground,smlen);
}

void die(const char * msg) {
	puts(msg);
	fflush(stdout);
	exit(1);
}

void dump_array_32(const crypto_uint32 *array, size_t size) {
	if (size == 0)
		return;
	for (size_t i = 0; i < size-1; i++) {
		printf("%02X ", array[i]);
	}
	printf("%02X", array[size-1]);
}
void dump_array(const unsigned char *array, size_t size) {
	if (size == 0)
		return;
	for (size_t i = 0; i < size-1; i++) {
		printf("%02X ", array[i]);
	}
	printf("%02X", array[size-1]);
}

#define BYTES (64 + 4)

const unsigned char pk[32] = {237, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 127};
unsigned char m[BYTES];
unsigned char sm[BYTES];
int main() {
	unsigned long long mlen_ = BYTES;
	unsigned long long *mlen = &mlen_;
	unsigned long long smlen = BYTES;

	sm[64] = 'a';
	sm[64+1] = 'b';
	sm[64+2] = 'c';
	sm[64+3] = 'd';

	int i, ret;
	unsigned char t2[32];
	ge25519 get1, get2;
	sc25519 schram, scs;
	unsigned char hram[crypto_hash_sha512_BYTES];

	ret = ge25519_unpackneg_vartime(&get1, pk);
	if (ret != 0)
		die("ge25519_unpackneg_vartime failed");

	get_hram(hram,sm,pk,m,smlen);

	sc25519_from64bytes(&schram, hram);

	sc25519_from32bytes(&scs, sm+32);

	ge25519_double_scalarmult_vartime(&get2, &get1, &schram, &ge25519_base, &scs);
	ge25519_pack(t2, &get2);

	printf("t2 = ");
	dump_array(t2, 32);
	printf("\n");

	ret = crypto_verify_32(sm, t2);
	if (ret != 0)
		die("crypto_verify_32 failed");

	puts("OK");
	return 0;
}
```

**Expected:** we seed public key to this value.

### analysis: Testing the idea (command 2)

We need to check what happens if we seed public key to this value. For this we need to write some C code and compile it. The fast & easy solution for me was to modify test.c and compile with make (Makefile needs to be fixed, left as an exercise for the reader). Skipping some of my intermediate experiments, and a bit of pain of writing C code, here's the code I wrote: The message for which signature is being verified is "abcd". Compile and run: WUT???!? OK, I just try with $y = q+1$ instead of $y

```bash
./test
t2 = 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 80
crypto_verify_32 failed
```

**Expected:** we seed public key to this value.

### analysis: Testing the idea (command 3)

We need to check what happens if we seed public key to this value. For this we need to write some C code and compile it. The fast & easy solution for me was to modify test.c and compile with make (Makefile needs to be fixed, left as an exercise for the reader). Skipping some of my intermediate experiments, and a bit of pain of writing C code, here's the code I wrote: The message for which signature is being verified is "abcd". Compile and run: WUT???!? OK, I just try with $y = q+1$ instead of $y

```bash
./test
t2 = 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
crypto_verify_32 failed
```

**Expected:** we seed public key to this value.

### exploitation: Final solution

We can start writing some exploit. I started with some template for communication: We can now try to write our $q+1$ and check if it worked: binary representation so this can take a few tries. And now it should be possible to write our own code to PROGRAM_INSTRUCTION_SEGMENT and run it: This fails with "The MCU crashed with error: invalid syntax (, line 1)". It's probably because we overwrite a prefix of some existing code (just like aCropalypse, LOL). I decided to pad my code with # (comment ch

```python3
#!/usr/bin/env python3

from pwn import *
context.encoding = 'utf8'
context.log_level = 'debug'

host = '9e7c46be84ff68bc91d94d09-1024-fused.challenge.master.camp.allesctf.net'
io = remote(host, 31337, ssl=True)

PROGRAM_INSTRUCTION_SEGMENT = 0
STATIC_DATA_SEGMENT = 1
DYNAMIC_DATA_SEGMENT = 2

def _choice(o):
    io.sendlineafter('5. Exit.\n\nChoice: ', o)

def create_new_mcu():
    _choice('1')

def flash_segment(segment, image, signature=None):
    if signature is None:
        signature = bytes(1)
    else:
        assert len(signature) == 64
    assert len(image) > 0
    assert len(signature) > 0

    _choice('2')
    io.sendlineafter('Segment: ', str(segment))
    io.sendlineafter('Image: ', image.hex())
    io.sendlineafter('Signature: ', signature.hex())

def dump_segment(segment):
    import hexdump
    _choice('3')
    io.sendlineafter('Segment: ', str(segment))
    io.recvuntil('Content: \n')
    return hexdump.restore(io.recvuntilS('\n\nMain menu:', drop=True))

def run_mcu():
    _choice('4')
```

**Expected:** code = b'''
[c for c in ().__class__.__base__.__subclasses__() if c.__name__ == 'BuiltinImporter'][0]().load_module('os').system('/bin/sh')
'''

### exploitation: Final solution (command 2)

We can start writing some exploit. I started with some template for communication: We can now try to write our $q+1$ and check if it worked: binary representation so this can take a few tries. And now it should be possible to write our own code to PROGRAM_INSTRUCTION_SEGMENT and run it: This fails with "The MCU crashed with error: invalid syntax (, line 1)". It's probably because we overwrite a prefix of some existing code (just like aCropalypse, LOL). I decided to pad my code with # (comment ch

```python3
my_pk = bytes([238, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 127])

while True:
    create_new_mcu()
    their_pk = dump_segment(STATIC_DATA_SEGMENT)[0:32]
    if all(a | b == a for a, b in zip(my_pk, their_pk)):
        print('Got it.')
        break
flash_segment(STATIC_DATA_SEGMENT, my_pk)
assert dump_segment(STATIC_DATA_SEGMENT)[0:32] == my_pk
```

**Expected:** code = b'''
[c for c in ().__class__.__base__.__subclasses__() if c.__name__ == 'BuiltinImporter'][0]().load_module('os').system('/bin/sh')
'''

### exploitation: Final solution (command 3)

We can start writing some exploit. I started with some template for communication: We can now try to write our $q+1$ and check if it worked: binary representation so this can take a few tries. And now it should be possible to write our own code to PROGRAM_INSTRUCTION_SEGMENT and run it: This fails with "The MCU crashed with error: invalid syntax (, line 1)". It's probably because we overwrite a prefix of some existing code (just like aCropalypse, LOL). I decided to pad my code with # (comment ch

```python3
signature = bytes([1] + [0]*63)

code = b'print(1+1)'

flash_segment(PROGRAM_INSTRUCTION_SEGMENT, code, signature)
run_mcu()

io.interactive()
io.close()
```

**Expected:** code = b'''
[c for c in ().__class__.__base__.__subclasses__() if c.__name__ == 'BuiltinImporter'][0]().load_module('os').system('/bin/sh')
'''

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2023-08-18-CCCampCTF/FusEd/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-08-18-CCCampCTF/FusEd/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
