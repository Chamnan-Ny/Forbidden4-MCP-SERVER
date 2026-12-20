# executor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4434CDA56DC5C962`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: rev/omega/src/host/executor.c
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/omega/src/host/executor.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

generated: verifier_prx[], verifier_prx_len

## Concept

generated: verifier_prx[], verifier_prx_len

## Objective

Use the documented executor script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- executor
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

generated: verifier_prx[], verifier_prx_len

**Expected:** The script's inputs and assumptions match the target.

### exploitation: executor

Run the documented executor script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#include "prismvm.h"
#include "verifier_prx.h" /* generated: verifier_prx[], verifier_prx_len */

#define PRX_HDR_SIZE 0x30u
#define PRX_MAC_OFF 0x10u
#define MAC_SIZE 32u

static long read_file(const char *path, uint8_t **out) {
    FILE *f = fopen(path, "rb");
    if (!f) {
        fprintf(stderr, "executor: open %s: %s\n", path, strerror(errno));
        return -1;
    }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *buf = malloc(sz > 0 ? (size_t)sz : 1);
    if (!buf || (sz > 0 && fread(buf, 1, (size_t)sz, f) != (size_t)sz)) {
        fprintf(stderr, "executor: read %s failed\n", path);
        fclose(f);
        free(buf);
        return -1;
    }
    fclose(f);
    *out = buf;
    return sz;
}

static int hexval(int ch) {
    if (ch >= '0' && ch = 'a' && ch = 'A' && ch > 8);
    b[2] = (uint8_t)(v >> 16);
    b[3] = (uint8_t)(v >> 24);
}

static int run_prx_mem(const uint8_t *img, size_t len) {
    CPU c;
    cpu_init(&c);
    if (load_prx_mem(&c, img, len) != 0) {
        mmu_deinit(&c.mmu);
        return -1;
    }
    setup_stack(&c);
    cpu_run(&c);
    int code = c.exit_code;
    mmu_deinit(&c.mmu);
    return code;
}

static int run_verifier(const uint8_t *secret, uint32_t slen,
                        const uint8_t *msg, uint32_t mlen, const uint8_t *tag) {
    int pipefd[2];
    if (pipe(pipefd) != 0) {
        perror("pipe");
        return -1;
    }

    pid_t pid = fork();
    if (pid \n", argv[0]);
        return 2;
    }
    const char *job = argv[1];

    /* Secret precedence: the SECRET env var (hex) if set, else the SECRET=
     * line in ./.env. */
    uint8_t *secret;
    long slen;
    const char *secret_hex = getenv("SECRET");
    if (secret_hex && *secret_hex) {
        slen = decode_secret(secret_hex, &secret);
    } else {
        slen = load_secret(".env", &secret);
    }
    if (slen < 0)
        return 1;

    uint8_t *jobbuf;
    long jsz = read_file(job, &jobbuf);
    if (jsz < 0) {
        free(secret);
        return 1;
    }
    if (jsz < (long)PRX_HDR_SIZE) {
        fprintf(stderr, "executor: %s too small to be a PRX\n", job);
        free(secret);
        free(jobbuf);
        return 1;
    }

    const uint8_t *tag = jobbuf + PRX_MAC_OFF;
    const uint8_t *msg = jobbuf + PRX_HDR_SIZE;
    uint32_t mlen = (uint32_t)(jsz - (long)PRX_HDR_SIZE);

    int vexit = run_verifier(secret, (uint32_t)slen, msg, mlen, tag);
    free(secret);

    if (vexit != 0) {
        fprintf(stderr, "[-] Verification failed\n");
        free(jobbuf);
        return 1;
    }
    fprintf(stderr, "[+] Verified\n");

    /* Run the job in the in-process VM. It inherits the runner's stdio. */
    int rc = run_prx_mem(jobbuf, (size_t)jsz);
    free(jobbuf);
    return rc < 0 ? 1 : rc;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `rev/omega/src/host/executor.c`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/omega/src/host/executor.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
