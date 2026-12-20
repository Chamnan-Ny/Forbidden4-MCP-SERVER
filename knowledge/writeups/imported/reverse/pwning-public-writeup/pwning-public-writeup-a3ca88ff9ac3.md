# no strings attached

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4BA84ABDAC858A3D`
> Repository: pwning/public-writeup
> Original path: 9447ctf2014/reversing/no_strings_attached/no_strings_attached.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2014/reversing/no_strings_attached/no_strings_attached.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** 9447 CTF 2014
**Difficulty:** 

## Description

Reversing, no strings attached. We notice an “authenticate” function, which does a decryption into a buffer and compares it with the user input. We run the binary in GDB and breakpoint at the return of decrypt. We note that it is not a regular string but a wide string from the wcscmp function. Therefore, displaying the memory address around the decrypted pointer, we get: We notice dumping the memory gives us the entire flag where each character of the flag is separated by 12 bytes of null bytes. We read off the string and get: <REDACTED_FLAG>

## Concept

Reversing, no strings attached. We notice an “authenticate” function, which does a decryption into a buffer and compares it with the user input. We run the binary in GDB and breakpoint at the return of decrypt. We note that it is not a regular string but a wide string from the wcscmp function. Therefore, displaying the memory address around the decrypted pointer, we get: We notice dumping the memory gives us the entire flag where each character of the flag is separated by 12 bytes of null bytes. We read off the string and get: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for no strings attached and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

gdb, strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
autheticate () {
  // …
  s2 = (wchar_t *)decrypt(&s, &dword_8048A70);
  result = (int)fgetws(ws, 0x2000, stdin);
  if ( result )
  {
    ws[wcslen(ws) - 1] = 0;
    if ( !wcscmp(ws, s2) )
      result = wprintf(&unk_8048B24);
    else
      result = wprintf(&unk_8048B84);
  }
  // …
}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
(gdb) x/40c $eax
0x804b948:  57 '9'  0 '\000'    0 '\000'    0 '\000'    52 '4'  0 '\000'    0 '\000'  0 '\000'
0x804b950:  52 '4'  0 '\000'    0 '\000'    0 '\000'    55 '7'  0 '\000'    0 '\000'  0 '\000'
0x804b958:  123 '{' 0 '\000'    0 '\000'    0 '\000'    121 'y' 0 '\000'    0 '\000'  0 '\000'
0x804b960:  111 'o' 0 '\000'    0 '\000'    0 '\000'    117 'u' 0 '\000'    0 '\000'  0 '\000'
0x804b968:  95 '_'  0 '\000'    0 '\000'    0 '\000'    97 'a'  0 '\000'    0 '\000'  0 '\000'

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2014/reversing/no_strings_attached/no_strings_attached.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2014/reversing/no_strings_attached/no_strings_attached.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
