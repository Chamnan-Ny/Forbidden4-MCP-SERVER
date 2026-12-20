# dna

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-23A63B07E1AC8128`
> Repository: TCP1P/TCP1P-CTF-Special-Crismas-2025
> Original path: Pwn/dna/src/backend/extension/dna.c
> Source: https://github.com/TCP1P/TCP1P-CTF-Special-Crismas-2025/blob/a059d2a6b10a7f3af450d8bf58046d2d5c3bb017/Pwn/dna/src/backend/extension/dna.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** TCP 1 P CTF Special Crismas 2025
**Difficulty:** 

## Description

include  include  include  include  define MAX_BUF 64 define XOR_KEY 0x7A define TARGET_ROLE 0x1337C0DE

## Concept

include  include  include  include  define MAX_BUF 64 define XOR_KEY 0x7A define TARGET_ROLE 0x1337C0DE

## Objective

Use the documented dna script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- dna
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  define MAX_BUF 64 define XOR_KEY 0x7A define TARGET_ROLE 0x1337C0DE

**Expected:** The script's inputs and assumptions match the target.

### exploitation: dna

Run the documented dna script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define MAX_BUF 64
#define XOR_KEY 0x7A
#define TARGET_ROLE 0x1337C0DE

typedef struct {
    char username[MAX_BUF];
    uint32_t check_val;
    volatile int role;
} Session;

int _hex_decode(const char* input, uint8_t* output, int max_len) {
    int len = 0;
    while(input[0] && input[1] && len > 1) ^ 0x8008;
        else sum >>= 1;
    }
    return sum;
}

int dna_process_packet(const char* hex_input) {
    Session sess;
    memset(&sess, 0, sizeof(Session));
    sess.role = 0;

    uint8_t raw[256];
    uint8_t payload[256];

    int total_len = _hex_decode(hex_input, raw, 256);
    if (total_len  total_len - 3) return 0;

    memcpy(payload, raw + 3, declared_len);
    _decrypt(payload, declared_len);

    uint16_t real_sum = _calc_checksum(payload, declared_len);
    if (real_sum != declared_sum) return 0;

    memcpy(sess.username, payload, declared_len);

    if (sess.role == TARGET_ROLE) {
        return TARGET_ROLE;
    }

    return sess.role;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TCP1P/TCP1P-CTF-Special-Crismas-2025`
- Path: `Pwn/dna/src/backend/extension/dna.c`
- Commit: `a059d2a6b10a7f3af450d8bf58046d2d5c3bb017`
- URL: https://github.com/TCP1P/TCP1P-CTF-Special-Crismas-2025/blob/a059d2a6b10a7f3af450d8bf58046d2d5c3bb017/Pwn/dna/src/backend/extension/dna.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
