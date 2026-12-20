# License check

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-815F33600647E981`
> Repository: ZeroDay-AGH/cyber-kampus-ctf-25-writeups
> Original path: license_check/README.md
> Source: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/license_check/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for License check.

## Concept

Reproduce the documented solution for License check and recover the flag.

## Objective

Reproduce the documented solution for License check and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
int __fastcall main(int argc, const char **argv, const char **envp)
{
  if ( argc == 2 )
  {
    if ( strlen(argv[1]) == 36 )
    {
      mangle(argv[1], 36LL);
      if ( !memcmp(argv[1], &target, 0x24uLL) )
      {
        puts("ACCESS GRANTED!");
        return 0;
      }
      else
      {
        puts("INVALID KEY.");
        return 1;
      }
    }
    else
    {
      puts("The key is wrong length");
      return 1;
    }
  }
  else
  {
    printf("Usage: %s \n", *argv);
    return 1;
  }
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
rodata:00000000000013E0 target          db 0A4h                 ; DATA XREF: main+A5↑o
.rodata:00000000000013E1                 db 0C8h
.rodata:00000000000013E2                 db 0CCh
.rodata:00000000000013E3                 db  80h
.rodata:00000000000013E4                 db 0BAh
                                            ...

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
unsigned __int64 __fastcall mangle(__int64 a1, unsigned __int64 a2)
{
  unsigned __int64 i; // [rsp+10h] [rbp-10h]
  unsigned __int64 v4; // [rsp+18h] [rbp-8h]

  v4 = __readfsqword(0x28u);
  for ( i = 0LL; i < a2; ++i )
  {
    if ( (i & 3) != 0 )
    {
      switch ( i & 3 )
      {
        case 1uLL:
          *(_BYTE *)(a1 + i) ^= 0xADu;
          break;
        case 2uLL:
          *(_BYTE *)(a1 + i) ^= 0xBEu;
          break;
        case 3uLL:
          *(_BYTE *)(a1 + i) ^= 0xEFu;
          break;
      }
    }
    else
    {
      *(_BYTE *)(a1 + i) ^= 0xDEu;
    }
  }
  return v4 - __readfsqword(0x28u);
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```py
def xor(a, b):
    return bytes(x^y for x, y in zip(a, b))

target = b'\xa4\xc8\xcc\x80\xba\xcc\xc7\x94\xa7\x9e\xcd\xb0\xe9\xc5\x8f\x9c\x81\xc6\xdb\x96\x81\xd8\xd0\x83\xee\xce\xd5\xda\x81\xea\xea\xae\x81\xfb\xf7\x92'
key = b'\xde\xad\xbe\xef'*9

print(xor(target, key))
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
b'<REDACTED_FLAG>'

## Source

- Repository: `ZeroDay-AGH/cyber-kampus-ctf-25-writeups`
- Path: `license_check/README.md`
- Commit: `a16b35c70c9fa1661f2997019b57770b3cbf17f8`
- URL: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/license_check/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
