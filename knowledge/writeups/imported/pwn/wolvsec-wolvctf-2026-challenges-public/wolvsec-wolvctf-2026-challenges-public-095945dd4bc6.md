# vuln

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E73B92F5449298D3`
> Repository: WolvSec/WolvCTF-2026-Challenges-Public
> Original path: Pwn/blue-market/challenge/vuln.c
> Source: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Pwn/blue-market/challenge/vuln.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** WolvCTF 2026 Challenges Public
**Difficulty:** 

## Description

Register-override helper used by the self-checkout firmware.
   (Provides a convenient pop rdi ; ret sequence in .text.)

## Concept

Register-override helper used by the self-checkout firmware.
   (Provides a convenient pop rdi ; ret sequence in .text.)

## Objective

Use the documented vuln script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- vuln
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

Register-override helper used by the self-checkout firmware.
   (Provides a convenient pop rdi ; ret sequence in .text.)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: vuln

Run the documented vuln script with challenge-specific values.

```c
#include 
#include 
#include 

/* Register-override helper used by the self-checkout firmware.
   (Provides a convenient pop rdi ; ret sequence in .text.) */
__asm__(
"restock_helper:\n"
"    pop %rdi\n"
"    ret\n"
);

void managerOverride(long code) {
    // Keep the flag path dependent on the argument when control flow is hijacked.
    char path[] = "flag.txt";
    unsigned long key = (unsigned long)code ^ 0xC0FFEEUL;
    for (size_t i = 0; i > (8 * i));
    if (code != 0xC0FFEE) {
        puts("Invalid override code. Transaction not voided.");
        return;
    }
    char flag[256];
    FILE *f = fopen(path, "r");
    if (f == NULL) { puts("flag.txt missing"); exit(1); }
    fgets(flag, sizeof(flag), f);
    printf("Override accepted. %s", flag);
    exit(0);
}

void checkout() {
    char buf[64];
    puts("=== Blue Market Self-Checkout ===");
    puts("Scan an item (enter item code): ");
    read(0, buf, 256);
    puts("Item not recognized. Please see an attendant.");
}

int main() {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);
    checkout();
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `WolvSec/WolvCTF-2026-Challenges-Public`
- Path: `Pwn/blue-market/challenge/vuln.c`
- Commit: `e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54`
- URL: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Pwn/blue-market/challenge/vuln.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
