# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-59285A5600CB2D57`
> Repository: Nautilus-Institute/quals-2022
> Original path: hash-it/src/main.c
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/hash-it/src/main.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2022
**Difficulty:** 

## Description

If they can't figure out shellcode_len needs to be page-aligned that's
       their problem.

## Concept

If they can't figure out shellcode_len needs to be page-aligned that's
       their problem.

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- miscellaneous

## Tools

file, openssl

## Phases

### analysis: Review the documented script

If they can't figure out shellcode_len needs to be page-aligned that's
       their problem.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#include 

#define ALARM_SECONDS 10

void be_a_ctf_challenge() {
    alarm(ALARM_SECONDS);
}

typedef const EVP_MD * (* hash_algo_t)(void) ;

hash_algo_t HASH_ALGOS[] = {
    EVP_md5,
    EVP_sha1,
    EVP_sha256,
    EVP_sha512
};

int hash_byte(
    uint8_t input_byte_0,
    uint8_t input_byte_1,
    uint8_t * output_byte,
    const EVP_MD * (* evp_md)(void)
) {
    EVP_MD_CTX * mdctx;

    uint8_t input[2];
    input[0] = input_byte_0;
    input[1] = input_byte_1;

    if ((mdctx = EVP_MD_CTX_new()) == NULL) {
        return -1;
    }

    if (1 != EVP_DigestInit_ex(mdctx, evp_md(), NULL)) {
        return -1;
    }

    if (1 != EVP_DigestUpdate(mdctx, input, 2)) {
        return -1;
    }

    uint8_t * digest = malloc(EVP_MD_size(evp_md()));

    if (digest == NULL) {
        return -1;
    }

    unsigned int digest_len = 0;
    if (1 != EVP_DigestFinal_ex(mdctx, digest, &digest_len)) {
        return -1;
    }

    EVP_MD_CTX_free(mdctx);

    *output_byte = digest[0];

    free(digest);

    return 0;
}

int read_all(FILE * fh, void * buf, size_t len) {
    uint8_t * b8 = (uint8_t *) buf;
    size_t bytes_read = 0;
    while (bytes_read > 1) % 4])) {
            return -1;
        }
        shellcode_mem[i / 2] = new_byte;
    }

    /* If they can't figure out shellcode_len needs to be page-aligned that's
       their problem. */
    void * mem = mmap(0,
                      shellcode_len / 2,
                      PROT_READ | PROT_WRITE | PROT_EXEC,
                      MAP_PRIVATE | MAP_ANONYMOUS,
                      -1,
                      0);

    memcpy(mem, shellcode_mem, shellcode_len / 2);

    ((void (*)()) mem)();

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `hash-it/src/main.c`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/hash-it/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
