---
id: challenge-background-46b7c5
name: Background
description: Public nahamcon ctf 2022 write-up for Background.
category: misc
triggers: [background, general, nahamcon ctf 2022]
tools: [python, file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-88cf82b01cba
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Background

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-88cf82b01cba.json` (`TECH-ED7920A6B8EEDDB6`)
**Source validation:** `imported`

## When to use

- Background
- general
- NahamCon CTF 2022

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
#include 
#include 
#include 
#include 

void win(int sig) {
    FILE *fp = NULL;
    char *flag = NULL;
    struct stat sbuf;

    if ((fp = fopen("flag.txt", "r")) == NULL) {
        puts("Failed to open the flag. If this is on the challenge server, contact an admin.");
        exit(EXIT_FAILURE);
    }

    if (fstat(fileno(fp), &sbuf)) {
        puts("Failed to get flag.txt file status. If this is on the challenge server, contact an admin.");
        exit(EXIT_FAILURE);
    }

    flag = calloc(sbuf.st_size + 1, sizeof(char));
    if (!flag) {
        puts("Failed to allocate memory.");
        exit(EXIT_FAILURE);
    }

    fread(flag, sizeof(char), sbuf.st_size, fp);
    puts(flag);

    free(flag);

    exit(EXIT_SUCCESS);
}

int main(void) {
    char buffer[2048];

    setbuf(stdin, NULL);
    setbuf(stdout, NULL);

    signal(SIGSEGV, win);

    puts("HACK THE PLANET!!!!!!");
    gets(buffer);

    return 0;
}
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
char buffer[2048];
```

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
gets(buffer);
```

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
if ((fp = fopen("flag.txt", "r")) == NULL) {
    puts("Failed to open the flag. If this is on the challenge server, contact an admin.");
    exit(EXIT_FAILURE);
}
```

## Placeholders to review

`FILE`, `NULL`, `EXIT_FAILURE`, `EXIT_SUCCESS`, `SIGSEGV`, `HACK`, `THE`, `PLANET`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
