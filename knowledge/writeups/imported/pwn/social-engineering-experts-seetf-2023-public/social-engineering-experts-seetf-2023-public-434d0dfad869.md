# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-52BF98B5B5AC63FC`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/pwn/Great-Expectations/dist/chall.c
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/pwn/Great-Expectations/dist/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

include  include  include  define floatbuffer_len 3 define string_len 0x107

## Concept

include  include  include  define floatbuffer_len 3 define string_len 0x107

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  define floatbuffer_len 3 define string_len 0x107

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
// gcc -no-pie -fno-stack-protector chall.c -o chall

#include 
#include 
#include 

#define floatbuffer_len 3
#define string_len 0x107

int idx;

void input_floats()
{
    char canary = 'A';
    char buffer[floatbuffer_len];

    for (idx = 0; idx < floatbuffer_len; idx++)
    {
        puts("Give me a crazy number!");
        scanf("%f", &buffer[idx]);
    }

    if (canary != 'A')
    {
        exit(0);
    }
}

int main()
{
    char canary = 'A';
    char buffer[string_len];

    setbuf(stdout, 0);
    setbuf(stdin, 0);

    puts("I live my life taking chances. Let's see how much of a risk-taker you are! Tell me an adventurous tale.");
    read(0, buffer, string_len);

    input_floats();

    if (canary != 'A')
    {
        exit(0);
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/pwn/Great-Expectations/dist/chall.c`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/pwn/Great-Expectations/dist/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
