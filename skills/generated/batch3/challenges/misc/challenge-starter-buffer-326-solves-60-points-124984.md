---
id: challenge-starter-buffer-326-solves-60-points-124984
name: Starter Buffer, 326 solves, 60 points)
description: We are given an executable named buffer and a c program called starter-buffer.
category: misc
triggers: [starter buffer 326 solves 60 points, general, 2023 buckeye ctf, starter, buffer, solves, points]
tools: [file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-dc254dd02e16
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Starter Buffer, 326 solves, 60 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-dc254dd02e16.json` (`TECH-7B4ED2BB43D16ED1`)
**Source validation:** `imported`

## When to use

- Starter Buffer, 326 solves, 60 points)
- general
- 2023 Buckeye CTF

## Steps

### 1. Introduction

We are given an executable named buffer and a c program called starter-buffer.

```bash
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

## Placeholders to review

`FILE`, `NULL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
