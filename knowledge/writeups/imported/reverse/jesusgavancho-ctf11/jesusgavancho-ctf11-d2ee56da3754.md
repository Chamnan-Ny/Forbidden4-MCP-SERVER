# Simple Encryptor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F4DE162965F32BBF`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Challenges/Reversing/Simple Encryptor/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Challenges/Reversing/Simple%20Encryptor/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

Public ctf 11 write-up for Simple Encryptor.

## Concept

Public ctf 11 write-up for Simple Encryptor.

## Objective

Reproduce the documented solution for Simple Encryptor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
int __fastcall main(int argc, const char **argv, const char **envp)
{
    char v3; // al
    char v5; // [rsp+7h] [rbp-39h]
    unsigned int seed[2]; // [rsp+8h] [rbp-38h] BYREF
    __int64 i; // [rsp+10h] [rbp-30h]
    FILE *stream; // [rsp+18h] [rbp-28h]
    size_t size; // [rsp+20h] [rbp-20h]
    void *ptr; // [rsp+28h] [rbp-18h]
    FILE *s; // [rsp+30h] [rbp-10h]
    unsigned __int64 v12; // [rsp+38h] [rbp-8h]

    v12 = __readfsqword(0x28u);

    // 文件内容读取
    stream = fopen("flag", "rb"); // 建立 flag 文件的指针，read byte
    fseek(stream, 0LL, 2);
    size = ftell(stream);
    fseek(stream, 0LL, 0);
    ptr = malloc(size);
    fread(ptr, size, 1uLL, stream);
    fclose(stream);

    // 随机化初始化
    seed[0] = time(0LL);
    srand(seed[0]);

    // 加密
    for (i = 0LL; i < (__int64)size; ++i )
    {
        *((_BYTE *)ptr + i) ^= rand();
        v3 = rand();
        v5 = *((_BYTE *)ptr + i);
        seed[1] = v3 & 7;
        *((_BYTE *)ptr + i) = __ROL1__(v5, v3 & 7);
    }

    // 文件写入指针
    s = fopen("flag.enc", "wb");
    // 写入随机化种子
    fwrite(seed, 1uLL, 4uLL, s);
    // 写入加密后文件内容
    fwrite(ptr, 1uLL, size, s);
    fclose(s);

    return 0;
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
#include 
#include 

unsigned char ror(unsigned char val, int shift) {
    shift %= 8;
    return (val>> shift) | ((val << (8 - shift)) & 0xFF);
}

int main() {
    FILE *f = fopen("flag.enc", "rb");
    unsigned int seed;
    fread(&seed, 4, 1, f);
    srand(seed);

    fseek(f, 0, SEEK_END);
    long size = ftell(f) - 4;
    fseek(f, 4, SEEK_SET);

    unsigned char *data = malloc(size);
    fread(data, 1, size, f);
    fclose(f);

    for (long i = 0; i < size; i++) {
        int r1 = rand();
        int r2 = rand();
        data[i] = ror(data[i], r2 & 7);
        data[i] ^= r1 & 0xFF;
    }

    FILE *out = fopen("flag.dec", "wb");
    fwrite(data, 1, size, out);
    fclose(out);
    free(data);
    return 0;
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
┌──(randark ㉿ kali)-[~/tmp]
└─$ gcc solve.c -o solve

┌──(randark ㉿ kali)-[~/tmp]
└─$ ./solve

┌──(randark ㉿ kali)-[~/tmp]
└─$ cat flag.dec
<REDACTED_FLAG>
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Challenges/Reversing/Simple Encryptor/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Challenges/Reversing/Simple%20Encryptor/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
