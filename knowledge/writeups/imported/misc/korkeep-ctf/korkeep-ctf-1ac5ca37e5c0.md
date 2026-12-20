# simple operation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A5B8325211EDA6D8`
> Repository: korkeep/CTF
> Original path: level1/simple-operation/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/simple-operation/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/836 주어진 바이너리를 분석하고 알맞은 값을 입력하면 플래그가 출력됩니다.

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/836 주어진 바이너리를 분석하고 알맞은 값을 입력하면 플래그가 출력됩니다.

## Objective

Reproduce the documented solution for simple operation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)

## Tools

ghidra

## Phases

### exploitation: Solve

1. ghidra 이용해서 분석된 코드 2. 로직 분석 후 flag 추출 완료

```c
undefined8 main(void)

{
  int iVar1;
  char local_42 [9];
  char local_39 [9];
  uint local_30;
  uint local_2c;
  char *local_28;
  int local_1c;
  char *local_18;
  uint local_10;
  int local_c;

  local_2c = 0;
  local_30 = 0;
  local_10 = 0;
  initialize();
  local_18 = (char *)malloc(0x45);
  local_1c = open("./flag",0);
  read(local_1c,local_18,0x45);
  close(local_1c);
  get_rand_num(&local_30);
  printf("Random number: %#x\n",(ulong)local_30);
  printf("Input? ");
  __isoc99_scanf(&DAT_00102034,&local_2c);
  local_10 = local_2c ^ local_30;
  snprintf(local_39,9,"%08x",(ulong)local_10);
  for (local_c = 0; local_c < 8; local_c = local_c + 1) {
    local_42[local_c] = local_39[7 - local_c];
  }
  printf("Result: %s\n",local_42);
  local_28 = "a0b4c1d7";
  iVar1 = strcmp(local_42,"a0b4c1d7");
  if (iVar1 == 0) {
    puts("Congrats!");
    puts(local_18);
  }
  else {
    puts("Try again");
  }
  return 0;
}
```

### exploitation: Solve (command 2)

1. ghidra 이용해서 분석된 코드 2. 로직 분석 후 flag 추출 완료

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `korkeep/CTF`
- Path: `level1/simple-operation/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/simple-operation/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
