# title fetch v2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E9A7508FA50C3AAF`
> Repository: scriptCTF/scriptCTF2026-OfficialWriteups
> Original path: Pwn/FaaS 2/src/title_fetch_v2.c
> Source: https://github.com/scriptCTF/scriptCTF2026-OfficialWriteups/blob/1116819e74a78912a74a73a4dbbcfcf89be4ce05/Pwn/FaaS%202/src/title_fetch_v2.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  include  include  include  define TITLE_MAX 512

## Concept

include  include  include  include  include  define TITLE_MAX 512

## Objective

Use the documented title fetch v2 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- title fetch v2
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  define TITLE_MAX 512

**Expected:** The script's inputs and assumptions match the target.

### exploitation: title fetch v2

Run the documented title fetch v2 script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define TITLE_MAX 512
char flag[75] = {0};

// These are redacted purposefully
static int fetch_title(const char *host, char *out, size_t outlen)
{
    return 0;
}

static int validate_title(const char *title)
{
    return 1;
}

static int validate_host(const char *host)
{
    return 1;
}

static void fetching_animation(void)
{
    const char spin[] = "|/-\\";
    for (int i = 0; i < 30; i++) {
        printf("\rfetching... %c", spin[i % 4]);
        fflush(stdout);
        usleep(100000);
    }
    printf("\r                    \r");
    fflush(stdout);
}

int main(int argc, char **argv)
{
    char host[256];

    if (argc < 2) {
        printf("usage: %s <REDACTED_FLAG>\n", argv[0]);
        return 1;
    }
    strncpy(flag, argv[1], sizeof flag - 1);
    flag[sizeof flag - 1] = '\0';

    for (;;) {
        printf("enter host: ");
        fflush(stdout);
        if (!fgets(host, sizeof host, stdin)) {
            fprintf(stderr, "error\n");
            break;
        }
        host[strcspn(host, "\r\n")] = '\0';

        if (!validate_host(host)) {
            printf("hacking attempt detected\n");
            continue;
        }

        char title[TITLE_MAX];
        if (fetch_title(host, title, sizeof title) != 0) {
            fprintf(stderr, "error: could not fetch title\n");
            continue;
        }
        printf("validating title: %s\n", title);

        fetching_animation();

        if (!validate_title(title)) {
            printf("hacking attempt detected\n");
            continue;
        }
        printf("title secure\n");

        char fresh[TITLE_MAX];
        if (fetch_title(host, fresh, sizeof fresh) != 0) {
            fprintf(stderr, "error\n");
            continue;
        }

        printf("completed fetching: %s\n", fresh);
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `scriptCTF/scriptCTF2026-OfficialWriteups`
- Path: `Pwn/FaaS 2/src/title_fetch_v2.c`
- Commit: `1116819e74a78912a74a73a4dbbcfcf89be4ce05`
- URL: https://github.com/scriptCTF/scriptCTF2026-OfficialWriteups/blob/1116819e74a78912a74a73a4dbbcfcf89be4ce05/Pwn/FaaS%202/src/title_fetch_v2.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
