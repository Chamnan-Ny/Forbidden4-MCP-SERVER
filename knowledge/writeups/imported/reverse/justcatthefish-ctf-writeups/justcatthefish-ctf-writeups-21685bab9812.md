# Interweave challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7736B1E2F224A880`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-09-17-0CTF/interweave/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-09-17-0CTF/interweave/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2022 09 17 0 CTF
**Difficulty:** 

## Description

In this task we got a link to a webpage (called platform penguin) where we could request the creation or destruction of a container to which we could then connect and interact with a binary, that was also provided. The challenge had 4 "levels", each one being a flag printed under some conditions by this binary. Therefore this challenge starts from reverse engineering this binary.

## Concept

In this task we got a link to a webpage (called platform penguin) where we could request the creation or destruction of a container to which we could then connect and interact with a binary, that was also provided. The challenge had 4 "levels", each one being a flag printed under some conditions by this binary. Therefore this challenge starts from reverse engineering this binary.

## Objective

Reproduce the documented solution for Interweave challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reverse engineering
- Reverse engineering (command 2)
- Reverse engineering (command 3)
- Getting flag1

## Tools

python, gdb, file

## Phases

### analysis: Reverse engineering

I have opened the binary in IDA for disassembly and decompilation. The binary consists primarily of a single large main() function. I started my analysis by looking at the code at the top (minimal fixed were applied in IDA, such as changing decimals to hex numbers, changing types/names and fixing IDA adding the addresses of two globals together): The code seems to generate 16 blocks of 0xC00 random values, store each of these blocks in parts of a global structure (unk_15100), convert them to bas

```c
setvbuf(stdin, 0LL, 1, 0LL);
  setvbuf(stdout, 0LL, 2, 0LL);
  setvbuf(stderr, 0LL, 2, 0LL);
  s2 = (uint8_t *)&unk_15100;
  v3 = (uint8_t *)&unk_15100 + 0x2C240;
  v4 = (uint8_t *)&unk_15100;
  do
  {
    *((_DWORD *)v4 + 0xB00) = 0;
    for ( i = 0; i > 2];
      v11 = *(v9 - 2);
      *(v8 - 3) = base64_table[(v11 >> 4) | (16 * v10) & 0x30];
      v12 = *(v9 - 1) & 0x3F;
      *(v8 - 2) = base64_table[(*(v9 - 1) >> 6) | (4 * v11) & 0x3C];
      *(v8 - 1) = base64_table[v12];
    }
    while ( v143 != v8 ); // v143 is the next variable after b64buf, this would be more appropriate to write as &b64buf[4096]
    v7 += 0x2C24;
    v143[0] = 0;
    puts(b64buf);
  }
  while ( v3 != v7 );
```

**Expected:** We see that this code overrides data in filler_C00 with presumably decoded base64, and also stores a number into unknown_2000.

### analysis: Reverse engineering (command 2)

I have opened the binary in IDA for disassembly and decompilation. The binary consists primarily of a single large main() function. I started my analysis by looking at the code at the top (minimal fixed were applied in IDA, such as changing decimals to hex numbers, changing types/names and fixing IDA adding the addresses of two globals together): The code seems to generate 16 blocks of 0xC00 random values, store each of these blocks in parts of a global structure (unk_15100), convert them to bas

```c
struct Element {
  uint8_t  random_data[0xC00];
  uint8_t  filler_C00[0x2000];
  uint32_t unknown_2000;
  uint8_t  filler_2C04[0x20];
};
```

**Expected:** We see that this code overrides data in filler_C00 with presumably decoded base64, and also stores a number into unknown_2000.

### analysis: Reverse engineering (command 3)

I have opened the binary in IDA for disassembly and decompilation. The binary consists primarily of a single large main() function. I started my analysis by looking at the code at the top (minimal fixed were applied in IDA, such as changing decimals to hex numbers, changing types/names and fixing IDA adding the addresses of two globals together): The code seems to generate 16 blocks of 0xC00 random values, store each of these blocks in parts of a global structure (unk_15100), convert them to bas

```c
do
  {
    for ( j = 0LL; j != 0x2AA8; ++j )
    {
      v16 = getc(stdin);
      if ( v16 == -1 || v16 == '\n' )
      {
        if ( (_DWORD)j )
        {
          j = (int)j;
          v36 = (int)j - 1LL;
          if ( b64buf[(int)j - 1] == '=' )
          {
            j = (int)j - 2LL;
            if ( b64buf[j] != '=' )
              goto LABEL_230;
          }
          goto LABEL_65;
        }
lbl_exit_1:
        exit(1);
      }
      b64buf[j] = v16;
    }
    v17 = 0x2AA8LL;
    if ( v143[0x1AA7] != '=' )
      goto LABEL_17;
    if ( v143[0x1AA6] == '=' )
      ...
    ...

    v37 = j & 3;
    if ( v37 == 2 )
    {
      v41 = b64buf[v20];
      v42 = v41 - 'A';
      if ( (unsigned __int8)(v41 - 'A') > 0x19u )
      {
        if ( (unsigned __int8)(v41 - 'a') > 0x19u )
        {
          if ( (unsigned __int8)(v41 - '0') > 4) & 3;
      LODWORD(v19) = v19 + 1;
    }
    else if ( v37 == 3 )
    {
      ...
    }
    else if ( v37 == 3 )
    {
    ...
    }
    if ( (unsigned int)(v19 - 1) > 0x2AA7 )
      goto lbl_exit_1;
    *((_DWORD *)filler_C00 + 0x800) = v19;  // This actually writes to unknown_2000
    filler_C00 += 0x2C24;
    v13 += (int)v19 < 4097;
  }
```

**Expected:** We see that this code overrides data in filler_C00 with presumably decoded base64, and also stores a number into unknown_2000.

### flag_recovery: Getting flag1

In order to get the executable to print any flags, we have to create the text files first: I found this web page that contained an example of an ELF printing hello world: https://nathanotterness.com/2021/10/tiny_elf_modernized.html I took the example from "Removing Section Information" as the base program and minimally modified it (replaced the string 'Hello, world!\n' with 'replaceme' and hardcoded the length to 0xC00). The modified asm program is named flag1.asm and can be compiled using: This

```bash
echo flag1 > flag1.txt
echo flag2 > flag2.txt
echo flag3 > flag3.txt
echo flag4 > flag4.txt
```

**Expected:** nasm -f bin -o flag1 flag1.asm

### flag_recovery: Getting flag1 (command 2)

In order to get the executable to print any flags, we have to create the text files first: I found this web page that contained an example of an ELF printing hello world: https://nathanotterness.com/2021/10/tiny_elf_modernized.html I took the example from "Removing Section Information" as the base program and minimally modified it (replaced the string 'Hello, world!\n' with 'replaceme' and hardcoded the length to 0xC00). The modified asm program is named flag1.asm and can be compiled using: This

```bash
python3 flag1.py
```

**Expected:** nasm -f bin -o flag1 flag1.asm

### flag_recovery: Getting flag2 and flag3

The difficulty is raised a little bit. We do not have enough space to embed all the data blobs to self-compute the SHA256 the straightforward way. Instead we will need to embed the partial SHA256 state for the ELFs. We obviously can't hash the part of the executable that contains the hashes, so we will need to put it at the end of the ELF executable and align it to 64 bytes to simplify the implementation. The sufficient SHA256 state is eight 32-bit numbers. Therefore we will need 0x200 bytes to

```python
hashes_offset = 0x1000  # I decided to locate the hashes at file offset 0x1000 / VA 0x29000

# pad the elf files to hashes_offset bytes
elfs = [b + b'\x00'*(hashes_offset-len(b)) for b in elfs]

# generate the hash states for all the elf files and merge them together
hashes = b''.join([sha256.generate_hash(b) for b in elfs])

# append the hashes to the elf files
elfs = [b + hashes for b in elfs]
```

**Expected:** nasm -f bin -o flag3 flag3.asm
python3 flag3.py

### flag_recovery: Getting flag2 and flag3 (command 2)

The difficulty is raised a little bit. We do not have enough space to embed all the data blobs to self-compute the SHA256 the straightforward way. Instead we will need to embed the partial SHA256 state for the ELFs. We obviously can't hash the part of the executable that contains the hashes, so we will need to put it at the end of the ELF executable and align it to 64 bytes to simplify the implementation. The sufficient SHA256 state is eight 32-bit numbers. Therefore we will need 0x200 bytes to

Documented artifact:
void compute_final_hash() {
    uint8_t *hashes = (uint8_t*)0x29000;

    uint8_t finalblock[0x40] = {0x80, 0};
    finalblock[0x40 - 2] = 0x90;

    for (int i = 0; i < 16; i++) {
        SHA256_CTX ctx = *(SHA256_CTX*)&hashes[0x20*i];
        for (int j = 0; j < 16 * 0x20; j += 0x40)
            sha256_transform(&ctx, &hashes[j]);
        sha256_transform(&ctx, finalblock);

        for (int j = 0; j < 8; j++)
            ctx.state[j] = __builtin_bswap32(ctx.state[j]);

        // write() syscall
        long ret;
        asm volatile (
        "syscall"
        : "=a" (ret)
        : "0"(1), "D"(1), "S"(ctx.state), "d"(0x20)
        : "rcx", "r11", "memory"
        );
    }
}

**Expected:** nasm -f bin -o flag3 flag3.asm
python3 flag3.py

### flag_recovery: Getting flag2 and flag3 (command 3)

The difficulty is raised a little bit. We do not have enough space to embed all the data blobs to self-compute the SHA256 the straightforward way. Instead we will need to embed the partial SHA256 state for the ELFs. We obviously can't hash the part of the executable that contains the hashes, so we will need to put it at the end of the ELF executable and align it to 64 bytes to simplify the implementation. The sufficient SHA256 state is eight 32-bit numbers. Therefore we will need 0x200 bytes to

```bash
clang -S -masm=intel -Os -fno-stack-protector -fno-tree-vectorize -fno-asynchronous-unwind-tables -fno-builtin flag3_tmpcode.c
```

**Expected:** nasm -f bin -o flag3 flag3.asm
python3 flag3.py

### flag_recovery: Getting flag4

According to the challenge author, the intended solution to getting the flag4 was to use the SHA256 ni instructions. However, I was unable to get my code below 0x200 bytes (I needed 0xC00 for the random data blob and 0x200 for the hashes, so to meet the target of 0x1000 bytes I only had 0x200 bytes left), so I was looking for a different solution. Compressing code was unlikely to net a significant benefit considering the decompressor would have to be a part of the ELF. The program was not able t

```py
from flag4_interp import do_interp
from flag4_main import do_main
from threading import Thread

CRED = b''

def t1():
    while True:
        do_interp(CRED)

def t2():
    import time
    time.sleep(0.05)
    do_main(8, CRED)

Thread(target=t1).start()
Thread(target=t2).start()
```

**Expected:** nasm -f bin -o flag4_interp flag4_interp.asm
nasm -f bin -o flag4_main flag4_main.asm

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-09-17-0CTF/interweave/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-09-17-0CTF/interweave/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
