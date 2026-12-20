# DSArrrrrgh

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C2D1471989F52090`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: REV/koreant/exploit/README.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/REV/koreant/exploit/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

Public ssd ctf 2025 challenges write-up for DSArrrrrgh.

## Concept

Public ssd ctf 2025 challenges write-up for DSArrrrrgh.

## Objective

Reproduce the documented solution for DSArrrrrgh and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
int __cdecl kv_init()
{
  u8 *v0; // rax
  u8 *v1; // r12
  __int64 v2; // r13
  unsigned int v3; // ebx
  char v4; // cl
  int v5; // eax
  __int64 i; // rax
  __int64 v7; // rdx
  u8 *v8; // rcx
  u8 *v9; // rsi
  unsigned int v10; // edi
  u8 v11; // r8
  u8 *v12; // rdx
  int v13; // r8d
  int v14; // edi
  int v15; // eax
  __int64 v16; // rbx
  u8 v17; // r13
  char v18; // r13
  char v19; // r13
  int v20; // r15d
  __int64 v21; // rbx
  char v22; // r14
  char v23; // r13
  int v24; // ebx
  _BYTE v26[19]; // [rsp-8Bh] [rbp-8Bh] BYREF
  __int64 v27; // [rsp-78h] [rbp-78h] BYREF
  __int128 v28; // [rsp-70h] [rbp-70h]
  __int64 v29; // [rsp-60h] [rbp-60h]
  __int64 v30; // [rsp-58h] [rbp-58h]
  __int64 v31; // [rsp-50h] [rbp-50h]
  __int64 v32; // [rsp-48h] [rbp-48h]
  __int64 v33; // [rsp-40h] [rbp-40h]
  unsigned __int64 v34; // [rsp-38h] [rbp-38h]
  unsigned __int64 retaddr; // [rsp+0h] [rbp+0h]

  _fentry__();
  v34 = __readgsqword(0x28u);
  g_target_hi = 0LL;
  v27 = 0x7105E9923A1764BLL;
  *(_QWORD *)&v28 = 0x4200EFBE58D36C2ALL;
  g_target_lo = 0LL;
  v0 = (u8 *)kmalloc_trace(
               kmalloc_caches[14 * ((0x61C8864680B583EBLL * (random_kmalloc_seed ^ retaddr)) >> 60) + 8],
               3264LL,
               256LL);
  tbox = v0;
  if ( !v0 )
    return -12;
  v1 = v0;
  v2 = 0LL;
  v3 = 324508639;
  do
  {
    v4 = 8 * (v2 & 3);
    if ( (unsigned __int64)(int)v2 >= 0x10 )
    {
      _ubsan_handle_out_of_bounds(&off_D20);
      v4 = 8 * (v2 & 3);
    }
    v5 = *((unsigned __int8 *)&v27 + v2++);
    v3 ^= v5 = 0x13 )
      _ubsan_handle_out_of_bounds(&off_CE0);
    v17 = a_[v16];
    if ( (unsigned __int64)(int)v16 >= 0x13 )
      _ubsan_handle_out_of_bounds(&off_CC0);
    v18 = b_[v16] + v17;
    if ( (unsigned __int64)(int)v16 >= 0x13 )
      _ubsan_handle_out_of_bounds(&off_CA0);
    v19 = c_[v16] + v18;
    if ( (unsigned __int64)(int)v16 >= 0x13 )
      _ubsan_handle_out_of_bounds(&off_C80);
    v26[v16++] = v19;
  }
  while ( v16 != 19 );
  v20 = 85;
  v21 = 0LL;
  v22 = 39;
  v23 = 27;
  v27 = *(_QWORD *)v26;
  *(_QWORD *)&v28 = *(_QWORD *)&v26[8];
  *(_DWORD *)((char *)&v28 + 7) = *(_DWORD *)&v26[15];
  transform_digest((const u8 *)&v27, &g_target_hi, &g_target_lo);
  do
  {
    if ( (unsigned __int64)(int)v21 >= 0x13 )
      _ubsan_handle_out_of_bounds(&off_C60);
    a_[v21] ^= v23;
    if ( (unsigned __int64)(int)v21 >= 0x13 )
      _ubsan_handle_out_of_bounds(&off_C40);
    b_[v21] ^= v22;
    if ( (unsigned __int64)(int)v21 >= 0x13 )
      _ubsan_handle_out_of_bounds(&off_C20);
    c_[v21++] ^= v20;
    v23 += 65;
    v22 += 125;
    v20 += 19;
  }
  while ( v21 != 19 );
  v24 = misc_register(&kv_dev);
  if ( v24 )
  {
    kfree(tbox);
    tbox = 0LL;
  }
  else
  {
    printk(&unk_7F8);
  }
  return v24;
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
do
{
  if ( (unsigned __int64)(int)v16 >= 0x13 )
    _ubsan_handle_out_of_bounds(&off_CE0);
  v17 = a_[v16];

  if ( (unsigned __int64)(int)v16 >= 0x13 )
    _ubsan_handle_out_of_bounds(&off_CC0);
  v18 = b_[v16] + v17;

  if ( (unsigned __int64)(int)v16 >= 0x13 )
    _ubsan_handle_out_of_bounds(&off_CA0);
  v19 = c_[v16] + v18;

  if ( (unsigned __int64)(int)v16 >= 0x13 )
    _ubsan_handle_out_of_bounds(&off_C80);
  v26[v16++] = v19;
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```py
print("Flag  :", bytes(sum(bytes.fromhex(h)[i] for h in ["0C 07 14 32 1E 0A 1B 15 28 1F 09 0A 0C 0F 08 0B 10 0E 29", "17 13 0B 28 19 05 0E 11 16 14 08 0B 07 09 0C 0D 0B 07 27", "30 39 25 21 34 21 36 25 31 2C 25 24 22 21 1C 1C 1E 1F 2D"]) & 255 for i in range(19)).decode())
```

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `REV/koreant/exploit/README.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/REV/koreant/exploit/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
