# Starter Buffer, 326 solves, 60 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B4ED2BB43D16ED1`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_buckeye_ctf/pwn_starter_buffer/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_buckeye_ctf/pwn_starter_buffer/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 Buckeye CTF
**Difficulty:** 

## Description

We are given an executable named buffer and a c program called starter-buffer.

## Concept

We are given an executable named buffer and a c program called starter-buffer.

## Objective

Reproduce the documented solution for Starter Buffer, 326 solves, 60 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction

## Tools

file

## Phases

### analysis: Introduction

We are given an executable named buffer and a c program called starter-buffer.

```text
#include 
#include 
#include 

void print_flag(void) {
    FILE* fp = fopen("flag.txt", "r");
    char flag[100];
    fgets(flag, sizeof(flag), fp);
    puts(flag);
}

int main(void) {
    // Ignore me
    setbuf(stdout, NULL);

    int flag = 0xaabdcdee;
    char buf[50] = {0};
	printf("Enter your favorite number: ");
	fgets(buf, 0x50, stdin);

    if(flag == 0x45454545){
        print_flag();
    }
    else{
        printf("Too bad! The flag is 0x%x\n", flag);
    }

    return 0;
}
```

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_buckeye_ctf/pwn_starter_buffer/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_buckeye_ctf/pwn_starter_buffer/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
