# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E78DD0F59C077F15`
> Repository: hackthebox/business-ctf-2025
> Original path: pwn/NeonCGI/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/pwn/NeonCGI/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

NeonCGI 15th 5 2025 Prepared By: clubby Challenge Author: s4muii Difficulty: Hard Classification: Official

## Concept

1. Auth Bypass in login_func function 2. Non-sufficient bounds check when inserting into the logs buffer. looking at the source code in append_log you can find this code snippet and it looks suspicious since the checked values are signed shorts instead of a more appropriate type for a size like size_t.

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- C/C++ Source Code Review.
- ret2printf.
- ret2libc.

## Tools

pwntools, checksec, file

## Phases

### analysis: Finding the vulnerability

1. Auth Bypass in login_func function 2. Non-sufficient bounds check when inserting into the logs buffer. looking at the source code in append_log you can find this code snippet and it looks suspicious since the checked values are signed shorts instead of a more appropriate type for a size like size_t.

```c
if(parse_post_data("password",password,MAX_PASSWORD+1)){
        if (strncmp(valid_password, password,strlen(password)) == 0) {
            // valid password route
            ...
        }}
```

### analysis: Finding the vulnerability (command 2)

1. Auth Bypass in login_func function 2. Non-sufficient bounds check when inserting into the logs buffer. looking at the source code in append_log you can find this code snippet and it looks suspicious since the checked values are signed shorts instead of a more appropriate type for a size like size_t.

```c
...
    if (logs_offset  MAX_LOGS_SIZE - 2)
        logs_offset = 0;
    ...
```

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `pwn/NeonCGI/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/pwn/NeonCGI/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
