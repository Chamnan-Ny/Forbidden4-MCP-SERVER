# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FC5B2E3A255611A3`
> Repository: downunderctf/Challenges_2024_Public
> Original path: crypto/poly1305-otm/src/chall.c
> Source: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/crypto/poly1305-otm/src/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Challenges 2024 Public
**Difficulty:** 

## Description

include  include  include  include  include  include  define TARGET_MESSAGE "I have broken Poly1305 one time MAC!"

## Concept

include  include  include  include  include  include  define TARGET_MESSAGE "I have broken Poly1305 one time MAC!"

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- crypto

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  define TARGET_MESSAGE "I have broken Poly1305 one time MAC!"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

#define TARGET_MESSAGE "I have broken Poly1305 one time MAC!"

void init() {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}

void menu() {
    puts("1. Get one-time MAC");
    puts("2. Verify one-time MAC");
    printf("> ");
}

void randomize_key(char* key) {
    if(getrandom(key, 16, 0) != 16) {
        printf("Failed to randomize key\n");
        exit(1);
    }
}

int bytes_fromhex(char* in, char* out) {
    size_t in_len = strlen(in);
    if(in_len % 2 != 0) return -1;

    for(int i = 0; i < in_len; i+=2) {
        char c1 = in[i];
        char c2 = in[i+1];
        if(!isxdigit(c1) || !isxdigit(c2)) {
            return -1;
        }
        char v = 0;
        v |= (c1 - (isdigit(c1) ? '0' : (islower(c1) ? 'W' : '7'))) << 4;
        v |= (c2 - (isdigit(c2) ? '0' : (islower(c2) ? 'W' : '7')));
        out[i / 2] = v;
    }

    return in_len / 2;
}

void get_otm(char* key) {
    char mac[16] = { 0 };
    char msg[65] = { 0 };

    randomize_key(key);

    printf("message: ");
    scanf("%64s", msg);
    int len = bytes_fromhex(msg, msg);
    if(len <= 0) {
        exit(1);
    }

    mbedtls_poly1305_mac(key, msg, len, mac);

    for(int i = 0; i < 16; i++) {
        printf("%02x", (unsigned char)mac[i]);
    }
    printf("\n");
}

void verify_otm(char* key) {
    char mac[16] = {0};
    char provided_mac[33] = {0};

    printf("mac: ");
    scanf("%32s", provided_mac);
    int len = bytes_fromhex(provided_mac, provided_mac);
    if(len != 16) {
        exit(1);
    }

    mbedtls_poly1305_mac(key, TARGET_MESSAGE, strlen(TARGET_MESSAGE), mac);

    if(memcmp(mac, provided_mac, 16) == 0) {
        system("cat flag.txt");
    } else {
        printf("Not the right MAC...\n");
    }
}

int main() {
    void (*option_funcs[2])(char*) = { get_otm, verify_otm };
    char key[16] = { 0 };
    int choice, i, remaining;
    remaining = 35;

    init();
    randomize_key(key);

    while(remaining--) {
        menu();
        scanf("%d", &choice);
        if(choice != 1 && choice != 2) exit(1);
        option_funcs[choice - 1](key);
    }

    printf("Good bye\n");
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `downunderctf/Challenges_2024_Public`
- Path: `crypto/poly1305-otm/src/chall.c`
- Commit: `f2797a33d8f5851508f37e854afceedf85eee8a3`
- URL: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/crypto/poly1305-otm/src/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
