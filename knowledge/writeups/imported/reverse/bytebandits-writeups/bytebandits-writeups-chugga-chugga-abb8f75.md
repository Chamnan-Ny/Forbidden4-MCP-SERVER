# chugga chugga

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-15F6F450582E3B69`
> Repository: ByteBandits/writeups
> Original path: b01lers-ctf-2020/reverse/chugga_chugga/jaiverma/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/b01lers-ctf-2020/reverse/chugga_chugga/jaiverma/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** B 01 Lers CTF 2020
**Difficulty:** 

## Description

Public b 01 lers ctf 2020 write-up for chugga chugga.

## Concept

Reproduce the documented solution for chugga chugga and recover the flag.

## Objective

Reproduce the documented solution for chugga chugga and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, ghidra, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
void main.main(void)

{
  undefined **ppuVar1;
  char cVar2;
  char cVar3;
  char *pcVar4;
  char *pcVar5;
  char **ppcVar6;
  char cVar7;
  byte bVar8;
  long in_FS_OFFSET;
  char **local_a0;
  undefined *local_28;
  undefined1 *local_20;
  undefined *local_18;
  char **local_10;
  
  ppcVar6 = local_a0;
  ppuVar1 = (undefined **)(*(long *)(in_FS_OFFSET + 0xfffffff8) + 0x10);
  if (&local_28 > 1) * cVar7 + 'n'))) ||
         ((((char)(pcVar5[0xd] + '\x01') != pcVar5[10] ||
           ((byte)(bVar8 * '\x03' + '\\') != pcVar5[10])) ||
          (((char)(pcVar5[0x14] + -99) != (char)(cVar7 * '\x02') ||
           ((bVar8 != (byte)(cVar7 * '\x04') || (cVar2 != pcVar5[0xe])))))))) goto code_r0x00493067;
      main.win();
    }
    else {
code_r0x00493067:
      local_a0 = os.Stdout;
      fmt.Fprintln();
    }
  }
  runtime.panicindex();
  do {
    invalidInstructionException();
  } while( true );
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python solve.py
sat
b''
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `b01lers-ctf-2020/reverse/chugga_chugga/jaiverma/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/b01lers-ctf-2020/reverse/chugga_chugga/jaiverma/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
