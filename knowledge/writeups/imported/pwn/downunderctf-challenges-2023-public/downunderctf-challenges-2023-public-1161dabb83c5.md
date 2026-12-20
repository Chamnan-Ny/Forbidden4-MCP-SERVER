# jail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F26128BBCA7613E`
> Repository: downunderctf/Challenges_2023_Public
> Original path: pwn/the-great-escape/src/jail.c
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/pwn/the-great-escape/src/jail.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

include  include  include  include  define ESCAPE_PLAN_LEN 128

## Concept

include  include  include  include  define ESCAPE_PLAN_LEN 128

## Objective

Use the documented jail script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- jail
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  define ESCAPE_PLAN_LEN 128

**Expected:** The script's inputs and assumptions match the target.

### exploitation: jail

Run the documented jail script with challenge-specific values.

```c
// gcc jail.c -o jail -lseccomp

#include 
#include 
#include 
#include 

#define ESCAPE_PLAN_LEN 128

typedef void (*escape_plan_t)();

void enable_jail()
{
  scmp_filter_ctx ctx = seccomp_init(SCMP_ACT_KILL);

  seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(read), 0);
  seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(openat), 0);
  seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(nanosleep), 0);
  seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(exit), 0);

  seccomp_load(ctx);
}

int main(int argc, char** argv)
{
  setvbuf(stdout, 0, 2, 0);
  setvbuf(stdin, 0, 2, 0);

  escape_plan_t escape_plan = (escape_plan_t)mmap(NULL, ESCAPE_PLAN_LEN,
      PROT_READ | PROT_WRITE | PROT_EXEC, MAP_PRIVATE | MAP_ANONYMOUS, 0, 0);

  if (escape_plan == NULL) {
    return 1;
  }

  printf("what is your escape plan?\n > ");
  fgets((char*)escape_plan, ESCAPE_PLAN_LEN - 1, stdin);

  enable_jail();
  escape_plan();

  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `pwn/the-great-escape/src/jail.c`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/pwn/the-great-escape/src/jail.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
