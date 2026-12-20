# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6638C3E84C7C9951`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Reverse/IDA2/solver.c
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Reverse/IDA2/solver.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

include  include  include  define KEY_LENGTH 16

## Concept

include  include  include  define KEY_LENGTH 16

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  include  define KEY_LENGTH 16

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```c
#include 
#include 
#include 

#define KEY_LENGTH 16

void generate_key(char *key, const char *seed) {
    unsigned long seed_value = 0;
    for (int i = 0; i < strlen(seed); i++) {
        seed_value = seed_value * 31 + seed[i];
    }
    
    srand(seed_value);
    for (int i = 0; i < KEY_LENGTH; i++) {
        key[i] = rand() % 256;
    }
}

void hex_to_bytes(const char *hex, unsigned char *bytes, int *length) {
    int len = strlen(hex) / 2;
    for (int i = 0; i < len; i++) {
        sscanf(hex + 2 * i, "%2hhx", &bytes[i]);
    }
    *length = len;
}

void xor_decrypt(const unsigned char *input, unsigned char *output, const unsigned char *key, int input_length, int key_length) {
    for (int i = 0; i < input_length; i++) {
        output[i] = input[i] ^ key[i % key_length];
    }
}

int main() {
    const char *hex_encrypted_text = "D8 23 D2 CD 27 08 D9 82 C9 6C AFFDADF39028B875D5CB0A258485C878B399B7BE";
    char key[KEY_LENGTH];
    const char *seed = "<REDACTED_FLAG>";
    generate_key(key, seed);
    printf("Key: ");
    printf("%s\n", key);

    unsigned char encrypted_bytes[1024];
    unsigned char decrypted_bytes[1024];
    int encrypted_length;
    
    hex_to_bytes(hex_encrypted_text, encrypted_bytes, &encrypted_length);

    xor_decrypt(encrypted_bytes, decrypted_bytes, key, encrypted_length, KEY_LENGTH);

    printf("Decrypted text: ");
    for (int i = 0; i < encrypted_length; i++) {
        printf("%c", decrypted_bytes[i]);
    }
    printf("\n");

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Reverse/IDA2/solver.c`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Reverse/IDA2/solver.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
