# meow (RE/Crypto/Pwn 365)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92B41CD54D09495B`
> Repository: p4-team/ctf
> Original path: 2017-02-10-codegate-quals/meow/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-02-10-codegate-quals/meow/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** 2017 02 10 Codegate Quals
**Difficulty:** 

## Description

Public 2017 02 10 codegate quals write-up for meow (RE/Crypto/Pwn 365).

## Concept

Public 2017 02 10 codegate quals write-up for meow (RE/Crypto/Pwn 365).

## Objective

Reproduce the documented solution for meow (RE/Crypto/Pwn 365) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pwntools

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```asm
lea     rdi, aHello?    ; "***** hello? *****\n>>> "
mov     eax, 0
call    _printf
mov     rdx, cs:__bss_start ; stream
lea     rax, [rbp+s]
mov     esi, 0Bh        ; n
mov     rdi, rax        ; s
call    _fgets
lea     rax, [rbp+s]
mov     rdi, rax
call    check_md5
mov     [rbp+var_1C], eax
cmp     [rbp+var_1C], 1
jnz     short ok
lea     rdi, aSorryBye  ; "Sorry, bye!"
call    _puts
mov     edi, 0          ; status
call    _exit
; ---------------------------------------------------------------------------

ok:
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```asm
check_md5       proc near               ; CODE XREF: main+152

var_98          = qword ptr -98h
var_90          = byte ptr -90h
s2              = byte ptr -30h
var_28          = qword ptr -28h
s1              = byte ptr -20h
var_4           = dword ptr -4

                push    rbp
                mov     rbp, rsp
                sub     rsp, 0A0h
                mov     [rbp+var_98], rdi
                mov     [rbp+var_4], 0
                mov     rax, 618F652224A9469Fh
                mov     qword ptr [rbp+s2], rax
                mov     rax, 14B97D8EE7DE0DA8h
                mov     [rbp+var_28], rax
                lea     rax, [rbp+var_90]
                mov     rdi, rax
                call    _MD5_Init
                mov     rcx, [rbp+var_98]
                lea     rax, [rbp+var_90]
                mov     edx, 0Ah
                mov     rsi, rcx
                mov     rdi, rax
                call    _MD5_Update
                lea     rdx, [rbp+var_90]
                lea     rax, [rbp+s1]
                mov     rsi, rdx
                mov     rdi, rax
                call    _MD5_Final
                lea     rcx, [rbp+s2]
                lea     rax, [rbp+s1]
                mov     edx, 10h        ; n
                mov     rsi, rcx        ; s2
                mov     rdi, rax        ; s1
                call    _strncmp
                test    eax, eax
                jz      short loc_1460
                mov     eax, 1
                jmp     short locret_1465
; ---------------------------------------------------------------------------

loc_1460:                               ; CODE XREF: check_md5+92
                mov     eax, 0

locret_1465:                            ; CODE XREF: check_md5+99
                leave
                retn
check_md5       endp
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
decrypt(&first_chunk, &our_password, first_len);
  decrypt(&second_chunk, &our_password, second_len);
  qmemcpy_(&blob_1, v17, first_len, &first_chunk);
  qmemcpy_(&blob_2, v16, second_len, &second_chunk);
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
__int64 sub_C45()
{
  int v1; // [sp+Ch] [bp-4h]@1

  v1 = 1;
  puts("- What kind of pet would you like to have?\n- Select the number of pet!");
  printf("1. angelfish\n2. bear\n3. cat\n4. dog\n5. I don't want pets\n# number = ");
  __isoc99_fscanf(_bss_start, "%1d", &v1);
  if ( v1  5 )
  {
    puts("*** bad number ***");
    exit(0);
  }
  switch ( v1 )
  {
    case 1:
      sub_C00();
      break;
    case 2:
      sub_C17();
      break;
    case 3:
      blob_1();  // <- here
      break;
    case 4:
      sub_C2E();
      break;
    case 5:
      exit(0);
      break;
  }
  return 0LL;
}
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
def decrypt_chunks(data, passw, k, sd, s0, st):
    """
    encrypt chunks with size k
    start with [s0 bytes from front] [k-s0 bytes from back]
    start with s=s0
    after every round add sd to s
    when s == st, change s to s0 again
    """
    buff = [0] * 16
    split = s0
    of = 0
    ob = len(data)
    for i in range(len(data) / k):
        for j in range(split):
            buff[j] = data[j + of]
        for j in range(k - split):
            buff[j + split] = data[split + ob - k + j]
        for j in range(k):
            buff[j] ^= passw[j]
        for j in range(split):
            data[j + of] = buff[j + k - split]
        for j in range(k - split):
            data[split + ob - k + j] = buff[j]
        of += split
        ob -= k - split
        if split == st:
            split = s0
        else:
            split += sd

def decrypt(data, passw):
    pass1 = [passw[2*i+1] for i in range(5)]

    decrypt_chunks(data, passw, 7, 2, 3, 7)
    decrypt_chunks(data, pass1, 5, -1, 5, 1)
    decrypt_chunks(data, passw, 10, 1, 4, 8)
    decrypt_chunks(data, passw, 10, 1, 4, 8)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
def encrypt_chunks(data, passw, k, sd, s0, st):
    """
    encrypt chunks with size k
    start with [s0 bytes from front] [k-s0 bytes from back]
    start with s=s0
    after every round add sd to s
    when s == st, change s to s0 again
    """
    buff = [0] * 16
    split = s0
    of = 0
    ob = len(data)
    for i in range(len(data) / k):
        for j in range(split):
            buff[j + k - split] = data[j + of]
        for j in range(k - split):
            buff[j] = data[split + ob - k + j]
        for j in range(k):
            buff[j] ^= passw[j]
        for j in range(split):
            data[j + of] = buff[j]
        for j in range(k - split):
            data[split + ob - k + j] = buff[j + split]
        of += split
        ob -= k - split
        if split == st:
            split = s0
        else:
            split += sd

def encrypt(data, passw):
    pass1 = [passw[2*i+1] for i in range(5)]

    encrypt_chunks(data, passw, 10, 1, 4, 8)
    encrypt_chunks(data, passw, 10, 1, 4, 8)
    encrypt_chunks(data, pass1, 5, -1, 5, 1)
    encrypt_chunks(data, passw, 7, 2, 3, 7)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-02-10-codegate-quals/meow/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-02-10-codegate-quals/meow/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
