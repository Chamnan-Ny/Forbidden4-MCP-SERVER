# 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8032C555BE9EF434`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/哈希三碰撞/src/2.c
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/哈希三碰撞/src/2.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  include  include  define MAX_INPUT_BYTES 1000 define MAX_HEX_INPUT (MAX_INPUT_BYTES * 2) define ROUNDS 100 define PATHS 100 define MAX_PATH_LENGTH 100

## Concept

include  include  include  include  define MAX_INPUT_BYTES 1000 define MAX_HEX_INPUT (MAX_INPUT_BYTES * 2) define ROUNDS 100 define PATHS 100 define MAX_PATH_LENGTH 100

## Objective

Use the documented 2 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- 2
- miscellaneous

## Tools

file, openssl

## Phases

### analysis: Review the documented script

include  include  include  include  define MAX_INPUT_BYTES 1000 define MAX_HEX_INPUT (MAX_INPUT_BYTES * 2) define ROUNDS 100 define PATHS 100 define MAX_PATH_LENGTH 100

**Expected:** The script's inputs and assumptions match the target.

### exploitation: 2

Run the documented 2 script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define MAX_INPUT_BYTES 1000
#define MAX_HEX_INPUT (MAX_INPUT_BYTES * 2)
#define ROUNDS 100
#define PATHS 100
#define MAX_PATH_LENGTH 100

int hex_to_bin(const char *hex, unsigned char *bin, size_t *bin_len) {
    size_t hex_len = strlen(hex);
    if (hex_len % 2 != 0 || hex_len > MAX_HEX_INPUT) {
        return -1;
    }
    size_t bytes_len = hex_len / 2;
    for (size_t i = 0; i  0 && str[len - 1] == '\n') {
        str[len - 1] = '\0';
    }
}

typedef struct {
    unsigned char salt1[MAX_INPUT_BYTES];
    size_t salt1_len;
    unsigned char salt2[MAX_INPUT_BYTES];
    size_t salt2_len;
} SaltPair;

typedef struct {
    SaltPair salts[MAX_PATH_LENGTH];
    int length;
} Path;

Path paths[PATHS];
Path path;

int main() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);

    unsigned char base[SHA256_DIGEST_LENGTH];
    unsigned char s1[SHA256_DIGEST_LENGTH], s2[SHA256_DIGEST_LENGTH];
    unsigned char buf1[2 * MAX_INPUT_BYTES + SHA256_DIGEST_LENGTH];
    unsigned char buf2[2 * MAX_INPUT_BYTES + SHA256_DIGEST_LENGTH];
    size_t len1, len2;
    char input_hex[MAX_HEX_INPUT + 2];

    printf("Initial data: ");
    if (fgets(input_hex, sizeof(input_hex), stdin) == NULL) {
        fprintf(stderr, "Invalid input\n");
        return 1;
    }
    trim_newline(input_hex);
    unsigned char initial_input[MAX_INPUT_BYTES];
    size_t initial_input_len;
    if (hex_to_bin(input_hex, initial_input, &initial_input_len) != 0) {
        fprintf(stderr, "Invalid input\n");
        return 1;
    }
    SHA256(initial_input, initial_input_len, base);
    memcpy(s1, base, SHA256_DIGEST_LENGTH);
    memcpy(s2, base, SHA256_DIGEST_LENGTH);

    for (int i = 0; i  MAX_PATH_LENGTH) {
            fprintf(stderr, "Invalid number of rounds\n");
            return 1;
        }

        unsigned char s[SHA256_DIGEST_LENGTH];
        memcpy(s, magic, SHA256_DIGEST_LENGTH);

        path.length = (int)n;

        for (int j = 0; j < n; j++) {
            unsigned char salt1[MAX_INPUT_BYTES], salt2[MAX_INPUT_BYTES];
            size_t salt1_len, salt2_len;

            printf("Round %d\n", j + 1);

            printf("Salt 1: ");
            if (fgets(input_hex, sizeof(input_hex), stdin) == NULL) {
                fprintf(stderr, "Invalid input\n");
                return 1;
            }
            trim_newline(input_hex);
            if (hex_to_bin(input_hex, salt1, &salt1_len) != 0) {
                fprintf(stderr, "Invalid input\n");
                return 1;
            }

            printf("Salt 2: ");
            if (fgets(input_hex, sizeof(input_hex), stdin) == NULL) {
                fprintf(stderr, "Invalid input\n");
                return 1;
            }
            trim_newline(input_hex);
            if (hex_to_bin(input_hex, salt2, &salt2_len) != 0) {
                fprintf(stderr, "Invalid input\n");
                return 1;
            }

            memcpy(path.salts[j].salt1, salt1, salt1_len);
            path.salts[j].salt1_len = salt1_len;
            memcpy(path.salts[j].salt2, salt2, salt2_len);
            path.salts[j].salt2_len = salt2_len;

            unsigned char buffer[2 * MAX_INPUT_BYTES + SHA256_DIGEST_LENGTH];
            size_t buf_len = salt1_len + SHA256_DIGEST_LENGTH + salt2_len;
            memcpy(buffer, salt1, salt1_len);
            memcpy(buffer + salt1_len, s, SHA256_DIGEST_LENGTH);
            memcpy(buffer + salt1_len + SHA256_DIGEST_LENGTH, salt2, salt2_len);

            SHA256(buffer, buf_len, s);
        }

        if (memcmp(s, base, SHA256_DIGEST_LENGTH) != 0) {
            fprintf(stderr, "Hash does not match\n");
            return 1;
        }

        int is_duplicate = 0;
        for (int k = 0; k < num_paths; k++) {
            if (paths[k].length != path.length) {
                continue;
            }
            int same = 1;
            for (int l = 0; l < path.length; l++) {
                if (paths[k].salts[l].salt1_len != path.salts[l].salt1_len ||
                    memcmp(paths[k].salts[l].salt1, path.salts[l].salt1, path.salts[l].salt1_len) != 0 ||
                    paths[k].salts[l].salt2_len != path.salts[l].salt2_len ||
                    memcmp(paths[k].salts[l].salt2, path.salts[l].salt2, path.salts[l].salt2_len) != 0) {
                    same = 0;
                    break;
                }
            }
            if (same) {
                is_duplicate = 1;
                break;
            }
        }

        if (is_duplicate) {
            fprintf(stderr, "Duplicate path\n");
            return 1;
        }

        paths[num_paths++] = path;
    }

    FILE *fp = fopen("flag3", "r");
    if (fp == NULL) {
        fprintf(stderr, "Can't open file\n");
        return 1;
    }
    int ch;
    while ((ch = fgetc(fp)) != EOF) {
        putchar(ch);
    }
    fclose(fp);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/哈希三碰撞/src/2.c`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/哈希三碰撞/src/2.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
