# picoctf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D67553B5E341001`
> Repository: jesusgavancho/obsidian
> Original path: labs/rev/picoctf/README.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/rev/picoctf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

Public picoctf write-up for picoctf.

## Concept

Reproduce the documented solution for picoctf and recover the flag.

## Objective

Reproduce the documented solution for picoctf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ARMssembly1

## Tools

file

## Phases

### analysis: ARMssembly1

Assemble the listing: Decompile the object file:

```text
#include

int func(int param_1) {
  return 0xd2a - param_1;
}

int main(undefined8 param_1,long param_2) {
  int iVar1;

  iVar1 = atoi(*(char **)(param_2 + 8));
  iVar1 = func(iVar1);
  if (iVar1 == 0) {
    iVar1 = puts("You win!");
  }
  else {
    iVar1 = puts("You Lose :(");
  }
  return iVar1;
}
```

**Expected:** $ aarch64-linux-gnu-gcc -static -c chall_1.S

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/rev/picoctf/README.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/rev/picoctf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
