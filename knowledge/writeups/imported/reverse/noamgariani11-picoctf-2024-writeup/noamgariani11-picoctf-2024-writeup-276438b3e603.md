# FactCheck

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F42E70ED3A180384`
> Repository: noamgariani11/picoCTF-2024-Writeup
> Original path: Reverse Engineering/FactCheck.md
> Source: https://github.com/noamgariani11/picoCTF-2024-Writeup/blob/a693f833275eb3afb8d272c3304d3f130d3f65da/Reverse%20Engineering/FactCheck.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

This binary is putting together some important piece of information... Can you uncover that information? Examine this file. Do you understand its inner workings?

## Concept

This binary is putting together some important piece of information... Can you uncover that information? Examine this file. Do you understand its inner workings?

## Objective

Reproduce the documented solution for FactCheck and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

wget, file, ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
std::__cxx11::basic_string<>::basic_string
            ((char *)flagFirstHalf,(allocator *)"<REDACTED_FLAG>");
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 0010130a to 0010130e has its CatchHandler @ 00101996 */
  std::__cxx11::basic_string<>::basic_string((char *)char_0,(allocator *)&DAT_0010201d);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 00101345 to 00101349 has its CatchHandler @ 001019b1 */
  std::__cxx11::basic_string<>::basic_string((char *)char_5,(allocator *)&DAT_0010201f);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 00101380 to 00101384 has its CatchHandler @ 001019cc */
  std::__cxx11::basic_string<>::basic_string((char *)char_d,(allocator *)&DAT_00102021);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 001013bb to 001013bf has its CatchHandler @ 001019e7 */
  std::__cxx11::basic_string<>::basic_string((char *)char_3,(allocator *)&DAT_00102023

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
charater = (char *)std::__cxx11::basic_string<>::operator[]((ulong)char_5);
  if (*charater ::operator+=(flagFirstHalf,char_e_3);
  }

  charater = (char *)std::__cxx11::basic_string<>::operator[]((ulong)char_6);
  if (*charater != 'A') {
    std::__cxx11::basic_string<>::operator+=(flagFirstHalf,char_9);
  }

  charater = (char *)std::__cxx11::basic_string<>::operator[]((ulong)char_3);
  charater2 = *charater;
  charater = (char *)std::__cxx11::basic_string<>::operator[]((ulong)char_e);
  if ((int)charater2 - (int)*charater == 3) {
    std::__cxx11::basic_string<>::operator+=(flagFirstHalf,char_3);
  }

  std::__cxx11::basic_string<>::operator+=(flagFirstHalf,char_d);
  std::__cxx11::basic_string<>::operator+=(flagFirstHalf,char_a);
  charater = (char *)std::__cxx11::basic_string<>::operator[]((ulong)char_a_2);
  if (*charater == 'G') {
    std::__cxx11::basic_string<>::operator+=(flagFirstHalf,char_a_2);
  }

  std::__cxx11::basic_string<>::operator+=(flagFirstHalf,char_2);
  std::__cxx11::basic_string<>::operator+=(flagFirstHalf,char_c);
  std::__cxx11::basic_string<>::operator+=(flagFirstHalf,char_0);
  std::__cxx11::basic_string<>::oper

## Source

- Repository: `noamgariani11/picoCTF-2024-Writeup`
- Path: `Reverse Engineering/FactCheck.md`
- Commit: `a693f833275eb3afb8d272c3304d3f130d3f65da`
- URL: https://github.com/noamgariani11/picoCTF-2024-Writeup/blob/a693f833275eb3afb8d272c3304d3f130d3f65da/Reverse%20Engineering/FactCheck.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
