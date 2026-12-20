# ret2dlresolve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F36739171113D37`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/stack/ret2dlresolve/README.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/ret2dlresolve/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

During a ret2dlresolve, the attacker tricks the binary into resolving a function of its choice (such as system) into the PLT. This then means the attacker can use the PLT function as if it was originally part of the binary, bypassing ASLR (if present) and requiring no libc leaks.

## Concept

During a ret2dlresolve, the attacker tricks the binary into resolving a function of its choice (such as system) into the PLT. This then means the attacker can use the PLT function as if it was originally part of the binary, bypassing ASLR (if present) and requiring no libc leaks.

## Objective

Reproduce the documented solution for ret2dlresolve and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Structures
- JMPREL
- JMPREL (command 2)
- SYMTAB

## Tools

gdb, strings

## Phases

### analysis: Structures

There are 3 structures we need to fake.

**Expected:** $readelf -d source

Dynamic section at offset 0x2f14 contains 24 entries:
  Tag        Type                         Name/Value
 0x00000005 (STRTAB)                     0x804825c
 0x00000006 (SYMTAB)                     0x804820c
 0x00000017 (JMPREL)                     0x80482d8
 [...]

### analysis: JMPREL

The JMPREL segment (.rel.plt) stores the Relocation Table, which maps each entry to a symbol. These entries are of type Elf32_Rel: The column name corresponds to our symbol name. The offset is the GOT entry for our symbol. info stores additional metadata. Note the due to this the R_SYM of gets is 1 as 0x107 >> 8 = 1.

Documented artifact:
$readelf -r source

Relocation section '.rel.dyn' at offset 0x2d0 contains 1 entry:
 Offset     Info    Type            Sym.Value  Sym. Name
0804bffc  00000206 R_386_GLOB_DAT    00000000   __gmon_start__

Relocation section '.rel.plt' at offset 0x2d8 contains 2 entries:
 Offset     Info    Type            Sym.Value  Sym. Name
0804c00c  00000107 R_386_JUMP_SLOT   00000000   gets@GLIBC_2.0
0804c010  00000307 R_386_JUMP_SLOT   00000000   __libc_start_main@GLIBC_2.0

### analysis: JMPREL (command 2)

The JMPREL segment (.rel.plt) stores the Relocation Table, which maps each entry to a symbol. These entries are of type Elf32_Rel: The column name corresponds to our symbol name. The offset is the GOT entry for our symbol. info stores additional metadata. Note the due to this the R_SYM of gets is 1 as 0x107 >> 8 = 1.

```c
typedef uint32_t Elf32_Addr;
typedef uint32_t Elf32_Word;
typedef struct
{
  Elf32_Addr    r_offset;               /* Address */
  Elf32_Word    r_info;                 /* Relocation type and symbol index */
} Elf32_Rel;
/* How to extract and insert information held in the r_info field.  */
#define ELF32_R_SYM(val)                ((val) >> 8)
#define ELF32_R_TYPE(val)               ((val) & 0xff)
```

### analysis: SYMTAB

Symbol information is stores here in an Elf32_Sym struct: The most important value here is st_name as this gives the offset in STRTAB of the symbol name. The other fields are not relevant to the exploit itself.

```c
typedef struct 
{ 
   Elf32_Word st_name ; /* Symbol name (string tbl index) */
   Elf32_Addr st_value ; /* Symbol value */ 
   Elf32_Word st_size ; /* Symbol size */ 
   unsigned char st_info ; /* Symbol type and binding */ 
   unsigned char st_other ; /* Symbol visibility under glibc>=2.2 */ 
   Elf32_Section st_shndx ; /* Section index */ 
} Elf32_Sym ;
```

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/stack/ret2dlresolve/README.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/ret2dlresolve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
