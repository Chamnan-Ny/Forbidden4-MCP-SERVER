# UntrustZone

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-737D2ED763086642`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/realworld-ctf-2022/untrustZone/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/realworld-ctf-2022/untrustZone/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** 2022
**Difficulty:** 

## Description

Public 2022 write-up for UntrustZone.

## Concept

TA runs in secure world, it has a simple stack BOF bug ASLR is totally ineffective and secure world address space is 32 bits ^ When debugging, patch this function to just return 0 so ASLR slide is always 0 When testing, just run 150 times (Up + Enter lol) brute works fine. Address space look like this (when aslr slide is 0) Stack and .text are based on same aslr base so no need for stack leak. Have extra space after stack segment that hold our params. Param pages are mapped to non secure world. However we cannot make Optee syscall with pointer in non-secure (param) pages as in/out pointer argument, it will fail with Access denied. If brute succeed, all request in same session are serviced by

## Objective

Reproduce the documented solution for UntrustZone and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

wget, gdb, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
__int64 __fastcall TA_InvokeCommandEntryPoint(void *session, uint32_t command, uint32_t param_types, TEE_Param *a4)
{
  unsigned int obj_id_sz; // w21
  void *obj_id; // x20 MAPDST
  unsigned int v8; // w0
  unsigned int v9; // w19
  unsigned int v11; // w0
  unsigned __int64 obj; // [xsp+48h] [xbp+48h] BYREF
  __int64 data[4]; // [xsp+50h] [xbp+50h] BYREF

  if ( command )
    return 0xFFFF0006;
  memset(data, 0, sizeof(data));
  if ( param_types != 0x55 )
  {
    return 0xFFFF0006;
  }
  else
  {
    obj_id_sz = a4->memref.size;
    obj_id = (void *)TEE_Malloc(obj_id_sz, 0);
    if ( obj_id )
    {
      TEE_MemMove((unsigned __int64)obj_id, (unsigned __int64)a4->memref.buffer, obj_id_sz);
      TEE_MemMove((unsigned __int64)data, (unsigned __int64)a4[1].memref.buffer, a4[1].memref.size);// <-- stack BOF
      v8 = TEE_CreatePersistentObject(1u, obj_id, obj_id_sz, 0x407u, 0LL, 0LL, 0, &obj);
      v9 = v8;
      if ( v8 )
      {
        EMSG("random_number_generate", 0x72u, 1u, 1u, "TEE_CreatePersistentObject failed 0x%08x", v8);
      }
      else
      {
        v11 = TEE_WriteObjectData(obj, (__int64)data, 0x20u);
        v9 = v11;
        if ( v11 )
        {
          EMSG("random_number_generate", 0x79u, 1u, 1u, "TEE_WriteObjectData failed 0x%08x", v11);
          TEE_CloseAndDeletePersistentObject1(obj);
        }
        else
        {
          TEE_CloseObject(obj);
        }
      }
      TEE_Free((__int64)obj_id);
    }
    else
    {
      return 0xFFFF000C;
    }
  }
  return v9;
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
unsigned __int64 get_pad_begin()
{
  unsigned int v0; // w0
  int v2; // [xsp+1Ch] [xbp+1Ch] BYREF

  v2 = 0;
  v0 = sub_E14D6CC(&v2, 4LL);
  if ( !v0 )
    return (unsigned __int64)(v2 & 0x7F) << 12; // <-- only 7 bits entropy
  sub_E1536EC("get_pad_begin", 714LL, 3LL, 1LL, "Random read failed: %#x", v0);
  return 0LL;
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
E/LD:  Status of TA b6c53aba-9669-4668-a7f2-205629d00f86
E/LD:   arch: aarch64
E/LD:  region  0: va 0x40004000 pa 0x0e300000 size 0x002000 flags rw-s (ldelf)
E/LD:  region  1: va 0x40006000 pa 0x0e302000 size 0x008000 flags r-xs (ldelf)
E/LD:  region  2: va 0x4000e000 pa 0x0e30a000 size 0x001000 flags rw-s (ldelf)
E/LD:  region  3: va 0x4000f000 pa 0x0e30b000 size 0x004000 flags rw-s (ldelf)
E/LD:  region  4: va 0x40013000 pa 0x0e30f000 size 0x001000 flags r--s
E/LD:  region  5: va 0x40014000 pa 0x00001000 size 0x012000 flags r-xs [0]
E/LD:  region  6: va 0x40026000 pa 0x00013000 size 0x00c000 flags rw-s [0]
E/LD:  region  7: va 0x40032000 pa 0x0e32e000 size 0x001000 flags rw-s (stack)
E/LD:  region  8: va 0x40033000 pa 0x76ca92b0 size 0x005000 flags rw-- (param)
E/LD:  region  9: va 0x40038000 pa 0x7f404cc8 size 0x001000 flags rw-- (param)
E/LD:   [0] b6c53aba-9669-4668-a7f2-205629d00f86 @ 0x40014000

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
gdb-multiarch random_aarch64_binary # do NOT use the optee kernel elf, gdb will get too smart because it sees its loading at the same address, don't do that shit. just pick some totally random unrelated binary and it should work. fuck it. gdbstubs always suck
gdb> optee
gdb> b *0xe100000 # break at entrypoint
gdb> c # wait for TZ optee entrypoint
gdb> b *0xE125A20 # breakpoint in syscall_storage_obj_open
gdb> c
gdb> b *0x400276c # breakpoint in TEE_OpenPersistentObject
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
D/TC:1 0 abort_handler:531 [abort] abort in User mode (TA will panic)
E/TC:? 0 
E/TC:? 0 User mode data-abort at address 0x1234567 (translation fault)
E/TC:? 0  esr 0x82000005  ttbr0 0x200000e191020   ttbr1 0x00000000   cidr 0x0 <-- esr = exception syndrome register (basically what kind of exception was it)
                                                                              <-- ttbr0 = user page table base (for low addresses. depending on value of TTBCR)
                                                                              <-- ttbr1 = kernel pagetable base (for high addresses)
E/TC:? 0  cpu #1          cpsr 0x40000100                                     <-- cpsr = flags register
E/TC:? 0  x0  aaaaaaaaaaaaaaaa x1  0000000000000001 <-- x0,x1,x2... = args . x0 = retval
E/TC:? 0  x2  2121212121212121 x3  0000000000000000
E/TC:? 0  x4  0000000040033000 x5  0000000000000000
E/TC:? 0  x6  ffffffffffffffff x7  0000000040033000
E/TC:? 0  x8  000000000000002d x9  0000000040029540
E/TC:? 0  x10 0000000000000000 x11 0000000000000000 <-- gpr's
E/TC:? 0  x12 0000000000000000 x13 0000000040032f80
E/TC:? 0  x14 0000000000000000 x15 0000000000000000
E/TC:? 0  x16 000000000e126100

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/realworld-ctf-2022/untrustZone/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/realworld-ctf-2022/untrustZone/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
