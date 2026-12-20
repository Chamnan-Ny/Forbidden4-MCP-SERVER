# PicoCTF: FactCheck

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8BE61CA0E945921`
> Repository: CUCTF/ctf-writeups
> Original path: picoctf/rev/fact-check/writeup.md
> Source: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/picoctf/rev/fact-check/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

We are given a binary named "bin". We are given no hints.

## Concept

We are given a binary named "bin". We are given no hints.

## Objective

Reproduce the documented solution for PicoCTF: FactCheck and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

file, ghidra

## Phases

### exploitation: Exploitation

Opening the file in Ghidra, we can begin analyzing it. Let's look at the main function (some parts truncated for brevity): The first thing we notice is that we are given the beginning of the flag: <REDACTED_FLAG>'s take note of the structure of this line: std::string::string(local_248,"<REDACTED_FLAG>",&local_249); The variable local_248 is assigned this beginning part of the flag using the allocator local_249. Therefore, other lines with this similar structure will also be

Documented artifact:
pcVar2 = (char *)std::string::operator[]((ulong)local_208);
  if (*pcVar2 < 'B') {
    std::string::operator+=(local_248,local_c8);
  }

**Expected:** /* WARNING: Removing unreachable block (ram,0x0010170c) */

undefined8 main(void)

{
  char cVar1;
  char *pcVar2;
  long in_FS_OFFSET;
  allocator local_249;
  string local_248 [32];
  ...
  string local_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  std::allocator::allocator();
                    /* try { // try from 001012cf to 001012d3 has its CatchHandler @ 00101975 */
  std::string::string(local_248,"<REDACTED_FLAG>",&local_249);
  std::allocator::~allocator((allocator *)&local_249);
  std::allocator::allocator();
                    /* try { // try from 0010130a to 0010130e has its CatchHandler @ 00101996 */
  std::string::string(local_228,"0",&local_249);
  std::allocator::~allocator((allocator *)&local_249);
  std::allocator::allocator();
                    /* try { // try from 00101345 to 00101349 has its CatchHandler @ 001019b1 */
  std::string::string(local_208,"5",&local_249);
  std::allocator

### exploitation: Exploitation (command 2)

Opening the file in Ghidra, we can begin analyzing it. Let's look at the main function (some parts truncated for brevity): The first thing we notice is that we are given the beginning of the flag: <REDACTED_FLAG>'s take note of the structure of this line: std::string::string(local_248,"<REDACTED_FLAG>",&local_249); The variable local_248 is assigned this beginning part of the flag using the allocator local_249. Therefore, other lines with this similar structure will also be

Documented artifact:
pcVar2 = (char *)std::string::operator[]((ulong)local_a8);
  if (*pcVar2 != 'A') {
    std::string::operator+=(local_248,local_68);
  }

**Expected:** /* WARNING: Removing unreachable block (ram,0x0010170c) */

undefined8 main(void)

{
  char cVar1;
  char *pcVar2;
  long in_FS_OFFSET;
  allocator local_249;
  string local_248 [32];
  ...
  string local_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  std::allocator::allocator();
                    /* try { // try from 001012cf to 001012d3 has its CatchHandler @ 00101975 */
  std::string::string(local_248,"<REDACTED_FLAG>",&local_249);
  std::allocator::~allocator((allocator *)&local_249);
  std::allocator::allocator();
                    /* try { // try from 0010130a to 0010130e has its CatchHandler @ 00101996 */
  std::string::string(local_228,"0",&local_249);
  std::allocator::~allocator((allocator *)&local_249);
  std::allocator::allocator();
                    /* try { // try from 00101345 to 00101349 has its CatchHandler @ 001019b1 */
  std::string::string(local_208,"5",&local_249);
  std::allocator

### exploitation: Exploitation (command 3)

Opening the file in Ghidra, we can begin analyzing it. Let's look at the main function (some parts truncated for brevity): The first thing we notice is that we are given the beginning of the flag: <REDACTED_FLAG>'s take note of the structure of this line: std::string::string(local_248,"<REDACTED_FLAG>",&local_249); The variable local_248 is assigned this beginning part of the flag using the allocator local_249. Therefore, other lines with this similar structure will also be

Documented artifact:
pcVar2 = (char *)std::string::operator[]((ulong)local_1c8);
  cVar1 = *pcVar2;
  pcVar2 = (char *)std::string::operator[]((ulong)local_148);
  if ((int)cVar1 - (int)*pcVar2 == 3) {
    std::string::operator+=(local_248,local_1c8);
  }

**Expected:** /* WARNING: Removing unreachable block (ram,0x0010170c) */

undefined8 main(void)

{
  char cVar1;
  char *pcVar2;
  long in_FS_OFFSET;
  allocator local_249;
  string local_248 [32];
  ...
  string local_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  std::allocator::allocator();
                    /* try { // try from 001012cf to 001012d3 has its CatchHandler @ 00101975 */
  std::string::string(local_248,"<REDACTED_FLAG>",&local_249);
  std::allocator::~allocator((allocator *)&local_249);
  std::allocator::allocator();
                    /* try { // try from 0010130a to 0010130e has its CatchHandler @ 00101996 */
  std::string::string(local_228,"0",&local_249);
  std::allocator::~allocator((allocator *)&local_249);
  std::allocator::allocator();
                    /* try { // try from 00101345 to 00101349 has its CatchHandler @ 001019b1 */
  std::string::string(local_208,"5",&local_249);
  std::allocator

## Source

- Repository: `CUCTF/ctf-writeups`
- Path: `picoctf/rev/fact-check/writeup.md`
- Commit: `735ab9bae56924b6ef14323a8f57b96076d0c19c`
- URL: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/picoctf/rev/fact-check/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
