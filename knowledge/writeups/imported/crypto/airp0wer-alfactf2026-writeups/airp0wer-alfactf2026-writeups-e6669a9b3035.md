# crypto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7240BE72C6A48C07`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: backpack/files/backpack_398b99e/backpack/src/crypto.c
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/backpack/files/backpack_398b99e/backpack/src/crypto.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

include "crypto.h" include  include  include  include

## Concept

include "crypto.h" include  include  include  include

## Objective

Use the documented crypto script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- crypto

## Tools

openssl

## Phases

### analysis: Review the documented script

include "crypto.h" include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: crypto

Run the documented crypto script with challenge-specific values.

```c
#include "crypto.h"
#include 
#include 
#include 
#include 

unsigned char g_session_key[AES_KEY_SIZE] = {0};

int init_session_key(void) {
    if (RAND_bytes(g_session_key, AES_KEY_SIZE) != 1) {
        fprintf(stderr, "failed to generate session key\n");
        return 0;
    }
    return 1;
}

static void print_openssl_error(const char *message) {
    fprintf(stderr, "%s\n", message);
}

int aes_encrypt_cbc(const unsigned char *plaintext, size_t plaintext_len, Buffer *output) {
    EVP_CIPHER_CTX *ctx = EVP_CIPHER_CTX_new();
    if (ctx == NULL) {
        print_openssl_error("failed to create encryption context");
        return 0;
    }

    unsigned char iv[AES_BLOCK_SIZE];
    if (RAND_bytes(iv, sizeof(iv)) != 1) {
        print_openssl_error("failed to generate IV");
        EVP_CIPHER_CTX_free(ctx);
        return 0;
    }

    size_t max_len = AES_BLOCK_SIZE + plaintext_len + AES_BLOCK_SIZE;
    if (!buffer_reserve(output, max_len)) {
        fprintf(stderr, "memory allocation failed\n");
        EVP_CIPHER_CTX_free(ctx);
        return 0;
    }

    memcpy(output->data, iv, sizeof(iv));

    if (EVP_EncryptInit_ex(ctx, EVP_aes_128_cbc(), NULL, g_session_key, iv) != 1) {
        print_openssl_error("failed to initialize AES-CBC encryption");
        EVP_CIPHER_CTX_free(ctx);
        return 0;
    }

    int produced = 0;
    int final_len = 0;
    if (EVP_EncryptUpdate(ctx, output->data + AES_BLOCK_SIZE, &produced, plaintext, (int)plaintext_len) != 1) {
        print_openssl_error("failed during AES-CBC encryption");
        EVP_CIPHER_CTX_free(ctx);
        return 0;
    }

    if (EVP_EncryptFinal_ex(ctx, output->data + AES_BLOCK_SIZE + produced, &final_len) != 1) {
        print_openssl_error("failed to finalize AES-CBC encryption");
        EVP_CIPHER_CTX_free(ctx);
        return 0;
    }

    output->len = AES_BLOCK_SIZE + (size_t)produced + (size_t)final_len;
    EVP_CIPHER_CTX_free(ctx);
    return 1;
}

int aes_decrypt_cbc(const unsigned char *input, size_t input_len, Buffer *output) {
    if (input_len data, &produced, ciphertext, (int)ciphertext_len) != 1) {
        print_openssl_error("failed during AES-CBC decryption");
        EVP_CIPHER_CTX_free(ctx);
        return 0;
    }

    if (EVP_DecryptFinal_ex(ctx, output->data + produced, &final_len) != 1) {
        fprintf(stderr, "ciphertext decryption failed\n");
        EVP_CIPHER_CTX_free(ctx);
        return 0;
    }

    output->len = (size_t)produced + (size_t)final_len;
    EVP_CIPHER_CTX_free(ctx);
    return 1;
}

int decrypt_first_two_blocks(const unsigned char *input, size_t input_len,
                             unsigned char plaintext[GZIP_PEEK_SIZE]) {
    if (input_len < AES_BLOCK_SIZE + AES_BLOCK_SIZE) {
        return 0;
    }

    size_t ciphertext_len = input_len - AES_BLOCK_SIZE;
    size_t decrypt_len = ciphertext_len < GZIP_PEEK_SIZE ? ciphertext_len : GZIP_PEEK_SIZE;
    
    decrypt_len = (decrypt_len / AES_BLOCK_SIZE) * AES_BLOCK_SIZE;
    if (decrypt_len == 0) {
        return 0;
    }

    EVP_CIPHER_CTX *ctx = EVP_CIPHER_CTX_new();
    if (ctx == NULL) {
        return 0;
    }

    if (EVP_DecryptInit_ex(ctx, EVP_aes_128_cbc(), NULL, g_session_key, input) != 1) {
        EVP_CIPHER_CTX_free(ctx);
        return 0;
    }
    if (EVP_CIPHER_CTX_set_padding(ctx, 0) != 1) {
        EVP_CIPHER_CTX_free(ctx);
        return 0;
    }

    memset(plaintext, 0, GZIP_PEEK_SIZE);

    int out_len = 0;
    int final_len = 0;
    int ok = EVP_DecryptUpdate(ctx, plaintext, &out_len, input + AES_BLOCK_SIZE, (int)decrypt_len) == 1 &&
             EVP_DecryptFinal_ex(ctx, plaintext + out_len, &final_len) == 1 &&
             (out_len + final_len) == (int)decrypt_len;
    EVP_CIPHER_CTX_free(ctx);
    return ok;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `backpack/files/backpack_398b99e/backpack/src/crypto.c`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/backpack/files/backpack_398b99e/backpack/src/crypto.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
