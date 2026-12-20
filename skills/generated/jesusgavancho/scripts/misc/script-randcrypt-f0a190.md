---
id: script-randcrypt-f0a190
name: randcrypt
description: xorshift is known to be weak, as are LCGs. * However, combining the two allows them to * cover each other's weaknesses. * * To ensure cryptographic quality we'll do 4 * rounds with different constants just to be * extra careful.
category: misc
triggers: [randcrypt, miscellaneous]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-boxpwnr-traces-0fa181115c8d
source_type: script
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# randcrypt

> Converted from a script record. **Reference only:** this is
> challenge-specific exploit or analysis code. Keep `auto: false`
> and `trusted: false` unless it is reviewed and tested against a
> fixture.

**Source:** `jesusgavancho-boxpwnr-traces-0fa181115c8d.json` (`TECH-38FE7E3F516C4D67`)
**Source validation:** `imported`

## When to use

- randcrypt
- miscellaneous

## Steps

### 1. Review the documented script

xorshift is known to be weak, as are LCGs. * However, combining the two allows them to * cover each other's weaknesses. * * To ensure cryptographic quality we'll do 4 * rounds with different constants just to be * extra careful.

**Expected:** The script's inputs and assumptions match the target.

### 2. randcrypt

Run the documented randcrypt script with challenge-specific values.

```bash
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

typedef __uint128_t u128;

#define U128_FROM64(hi, lo) ((((u128)(hi)) > 13) ^ x;
    x *= U128_FROM64(0xa064c0bdb010eab3ULL, 0xcb5a960584361b11ULL); /* 213199618262696451636191318471217650449 */
    x += U128_FROM64(0xca5e129f88544319ULL, 0x3e87d676b3f2f21eULL); /* 268992508776097813590527519319322194462 */

    /* Round 3 */
    x = (x > 23) ^ x;
    x *= U128_FROM64(0x6a257956638a8856ULL, 0x0427312461d8096dULL); /* 141092743552957380792894410589289843053 */
    x += U128_FROM64(0x7f226a22555b20e3ULL, 0xe790563048bad20aULL); /* 168990646213466405964429500161933890058 */

    return x;
}

static u128 bytes_to_u128_be(const uint8_t in[16]) {

    u128 v = 0;
    for (int i = 0; i = 0; i--) {
        out[i] = (uint8_t)(v & 0xff);
        v >>= 8;
    }
}

static int hex_nibble(int c) {

    if (c >= '0' && c = 'a' && c = 'A' && c = 0; i--) {
        uint8_t nibble = (uint8_t)(key & 0x0f);
        buf[i] = (nibble >= 4;
    }
    buf[32] = '\0';
    printf("%s\n", buf);
}

static ssize_t read_block(FILE *in, u128 *block, uint8_t buf[16]) {

    memset(buf, 0, 16);

    size_t off = 0;
    while (off  0) {
            last_block = block;
            have_last = 1;
        }

        if (write_block(out, block) != 0) {
            return -1;
        }

        /* Securely evolve the state for the next block */
        state = rng_next(state);

        if (n == 0) {
            done = 1;
        }
    }

    if (encrypt) {
        u128 len_block = total_len ^ state;
        if (write_block(out, len_block) != 0) {
            return -1;
        }
    } else {
        if (!have_last) {
            fprintf(stderr, "read failed: missing length block\n");
            return -1;
        }

        if (last_block > total_len) {
            fprintf(stderr, "read failed: length exceeds output\n");
            return -1;
        }

        if (last_block > (u128)INT64_MAX) {
            fprintf(stderr, "read failed: length too large\n");
            return -1;
        }

        if (fflush(out) != 0) {
            fprintf(stderr, "write failed: %s\n", strerror(errno));
            return -1;
        }

        if (ftruncate(fileno(out), (off_t)last_block) != 0) {
            fprintf(stderr, "truncate failed: %s\n", strerror(errno));
            return -1;
        }
    }

    return 0;
}

static int usage(const char *prog) {

    fprintf(stderr, "usage: %s -e srcfile dstfile\n", prog);
    fprintf(stderr, "       %s -d srcfile dstfile\n", prog);
    return 1;
}

int main(int argc, char **argv) {

    if (argc != 4) {
        return usage(argv[0]);
    }

    int encrypt = 0;
    if (strcmp(argv[1], "-e") == 0) {
        encrypt = 1;
    } else if (strcmp(argv[1], "-d") == 0) {
        encrypt = 0;
    } else {
        return usage(argv[0]);
    }

    const char *src = argv[2];
    const char *dst = argv[3];
    u128 key = 0;
    FILE *in = NULL;
    FILE *out = NULL;

    if (encrypt) {
        if (rng_init(&key) != 0) {
            fprintf(stderr, "failed to read /dev/urandom\n");
            return 1;
        }

        fprintf(stdout, "rand key (hex): ");
        print_key_hex(key);

    } else {
        char line[128];

        fprintf(stdout, "key (hex): ");

        if (!fgets(line, sizeof(line), stdin)) {
            fprintf(stderr, "failed to read key\n");
            return 1;
        }

        size_t len = strcspn(line, "\r\n");
        line[len] = '\0';
        if (parse_hex_u128(line, len, &key) != 0) {
            fprintf(stderr, "invalid key: expected 32 hex chars (128-bit).\n");
            return 1;
        }
    }

    in = fopen(src, "rb");
    if (!in) {
        fprintf(stderr, "failed to open %s: %s\n", src, strerror(errno));
        return 1;
    }

    out = fopen(dst, "wb");
    if (!out) {
        fprintf(stderr, "failed to open %s: %s\n", dst, strerror(errno));
        fclose(in);
        return 1;
    }

    if (process_file(in, out, key, encrypt) != 0) {
        fclose(in);
        fclose(out);
        return 1;
    }

    fclose(in);
    fclose(out);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Placeholders to review

`U128_FROM64`, `FILE`, `INT64_MAX`, `NULL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
