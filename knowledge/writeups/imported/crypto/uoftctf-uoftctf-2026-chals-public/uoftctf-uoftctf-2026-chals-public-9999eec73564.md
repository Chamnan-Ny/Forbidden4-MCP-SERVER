# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3EDC6218DC79B679`
> Repository: UofTCTF/uoftctf-2026-chals-public
> Original path: aes-aead/chall.c
> Source: https://github.com/UofTCTF/uoftctf-2026-chals-public/blob/8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac/aes-aead/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Uoftctf 2026 Chals Public
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  include "aes-gcm.h" define NUM_TEXTS 0x10 define BUF_SZ 0x178

## Concept

include  include  include  include  include  include  include  include  include "aes-gcm.h" define NUM_TEXTS 0x10 define BUF_SZ 0x178

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- crypto

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include "aes-gcm.h" define NUM_TEXTS 0x10 define BUF_SZ 0x178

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
#include 
#include 

#include "aes-gcm.h"

#define NUM_TEXTS 0x10
#define BUF_SZ 0x178

typedef struct {
    uint8_t buf[BUF_SZ];
    size_t len;
} Text;
_Static_assert(sizeof(Text) % 0x10 == 0, "Text size");

Text *texts[NUM_TEXTS] = {0};

int setup(){
    setvbuf(stdin,NULL,_IONBF,0);
    setvbuf(stdout,NULL,_IONBF,0);
}

void menu(){
    printf("1. Create Text\n2. Read Text\n3. Encrypt Text\n4. Decrypt Text\n5. Delete Text\n6. Exit\n");
}

int get_num(){
    int result;
    scanf("%d", &result);
    while (getchar() != '\n');
    return result;
}

static inline int get_text_idx(){
    int result = get_num();
    if (result = NUM_TEXTS)
        exit(1);
    return result;
}

void print_hex(const uint8_t *buf, size_t len) {
    for (size_t i = 0; i  ");
        int choice = get_num();
        switch (choice)
        {
        case 1:
            printf("Index: ");
            idx = get_text_idx();
            if (texts[idx] != NULL){
                printf("That index has been used\n");
                break;
            }

            texts[idx] = malloc(sizeof(Text));
            texts[idx]->len = read(STDIN_FILENO, texts[idx]->buf, BUF_SZ);
            encrypt_text(key, texts[idx]);
            break;
        case 2:
            printf("Index: ");
            idx = get_text_idx();
            if (texts[idx] == NULL){
                printf("That index is empty\n");
                break;
            }
            printf("Text: ");
            decrypt_text(key, texts[idx]);
            write(STDOUT_FILENO, texts[idx]->buf, texts[idx]->len);
            encrypt_text(key, texts[idx]);
            printf("\n");
            break;
        case 3:
            printf("Index: ");
            idx = get_text_idx();
            if (texts[idx] == NULL){
                printf("That index is empty\n");
                break;
            }
            decrypt_text(key, texts[idx]);
            printf("Ciphertext: ");
            ct = malloc(texts[idx]->len);
            read(randfd, iv, AES_BLOCK_SIZE);

            aes_aead_ae(key, AES_BLOCK_SIZE, iv, AES_BLOCK_SIZE, texts[idx]->buf, texts[idx]->len, "", 0, ct, tag);

            print_hex(tag, AES_BLOCK_SIZE);
            print_hex(iv, AES_BLOCK_SIZE);
            print_hex(ct, texts[idx]->len);
            printf("\n");

            free(ct);
            encrypt_text(key, texts[idx]);
            break;
        
        case 4:
            printf("Index: ");
            idx = get_text_idx();
            if (texts[idx] != NULL){
                printf("That index has been used\n");
                break;
            }

            printf("Ciphertext: ");

            ct = read_hex_as_bytes(&sz);

            if (ct == NULL || sz len = sz - (AES_BLOCK_SIZE * 2);
            res = aes_aead_ad(key, AES_BLOCK_SIZE, ct + AES_BLOCK_SIZE, AES_BLOCK_SIZE, ct + (AES_BLOCK_SIZE * 2), texts[idx]->len, "", 0, ct, texts[idx]->buf);
            if (res != 0) {
                printf("Invalid ciphertext\n");
                memset(ct, 0, sz);
                free(texts[idx]);
                texts[idx] = NULL;
                break;
            }
            memset(ct, 0, sz);
            free(ct);
            encrypt_text(key, texts[idx]);
            break;
        case 5:
            printf("Index: ");
            idx = get_text_idx();
            if (texts[idx] == NULL){
                printf("That index is empty\n");
                break;
            }
            free(texts[idx]);
            texts[idx] = NULL;
            break;
        case 6:
            repeat = 0;
            break;
        default:
            printf("That is not an option\n");
            break;
        }
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `UofTCTF/uoftctf-2026-chals-public`
- Path: `aes-aead/chall.c`
- Commit: `8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac`
- URL: https://github.com/UofTCTF/uoftctf-2026-chals-public/blob/8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac/aes-aead/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
