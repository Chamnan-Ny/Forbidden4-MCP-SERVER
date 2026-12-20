# title fetch v1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B5AE90A0452E729D`
> Repository: scriptCTF/scriptCTF2026-OfficialWriteups
> Original path: Pwn/FaaS/src/title_fetch_v1.c
> Source: https://github.com/scriptCTF/scriptCTF2026-OfficialWriteups/blob/1116819e74a78912a74a73a4dbbcfcf89be4ce05/Pwn/FaaS/src/title_fetch_v1.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  include  include  include  define TITLE_MAX 512 define _GNU_SOURCE

## Concept

include  include  include  include  include  define TITLE_MAX 512 define _GNU_SOURCE

## Objective

Use the documented title fetch v1 5 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- title fetch v1
- binary_exploitation
- title fetch v1 5
- fetch

## Tools

curl, file

## Phases

### analysis: Review the documented script

include  include  include  include  include  define TITLE_MAX 20

**Expected:** The script's inputs and assumptions match the target.

### exploitation: title fetch v1

Run the documented title fetch v1 script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define TITLE_MAX 20

static int fetch_title(const char *host, char *out, size_t outlen)
{
    char url[600];
    snprintf(url, sizeof url, "http://%s", host);

    int pipefd[2];
    if (pipe(pipefd) != 0)
        return -1;

    pid_t pid = fork();
    if (pid  0) {
        used += (size_t)r;
        if (used + 1 >= cap) {
            cap *= 2;
            char *nb = realloc(buf, cap);
            if (!nb) {
                free(buf);
                close(pipefd[0]);
                waitpid(pid, NULL, 0);
                return -1;
            }
            buf = nb;
        }
    }
    close(pipefd[0]);
    waitpid(pid, NULL, 0);
    buf[used] = '\0';

    char *start = NULL;
    for (char *p = buf; *p; p++) {
        if (strncasecmp(p, "');
            if (gt)
                start = gt + 1;
            break;
        }
    }
    if (!start) {
        free(buf);
        return -1;
    }

    char *end = strcasestr(start, "");
    if (!end)
        end = start + strlen(start);

    size_t len = (size_t)(end - start);
    if (len >= outlen)
        len = outlen - 1;
    memcpy(out, start, len);
    out[len] = '\0';

    free(buf);
    return 0;
}

static int validate_title(const char *title)
{
    for (const char *p = title; *p; p++) {
        if (*p == '%' || *p == '$')
            return 0;
    }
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

int main(void)
{

    char host[256];

    printf("enter host: ");
    fflush(stdout);
    if (!fgets(host, sizeof host, stdin)) {
        fprintf(stderr, "error\n");
        return 1;
    }
    host[strcspn(host, "\r\n")] = '\0';

    char title[TITLE_MAX];
    if (fetch_title(host, title, sizeof title) != 0) {
        fprintf(stderr, "error: could not fetch title\n");
        return 1;
    }
    printf("validating title: %s\n", title);

    fetching_animation();

    if (!validate_title(title)) {
        printf("hacking attempt detected\n");
        return 1;
    }
    printf("title secure\n");

    char fresh[TITLE_MAX];
    if (fetch_title(host, fresh, sizeof fresh) != 0) {
        fprintf(stderr, "error\n");
        return 1;
    }
    char flag[75] = {0};
    FILE *ff = fopen("flag.txt", "r");
    fgets(flag, sizeof flag, ff);
    flag[strcspn(flag, "\r\n")] = '\0';
    fclose(ff);

    char line[TITLE_MAX + 32];
    snprintf(line, sizeof line, "completed fetching: %s", fresh);
    printf(line);
    printf("\n");

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

include  include  include  include  define TITLE_MAX 512

**Expected:** The script's inputs and assumptions match the target.

### exploitation: title fetch v1 5

Run the documented title fetch v1 5 script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define TITLE_MAX 512

static int fetch_title(const char *host, char *out, size_t outlen)
{
    char cmd[600];
    snprintf(cmd, sizeof cmd, "curl -s -L --max-time 10 http://%s 2>/dev/null", host);

    FILE *fp = popen(cmd, "r");
    if (!fp)
        return -1;

    size_t cap = 65536, used = 0;
    char *buf = malloc(cap);
    if (!buf) {
        pclose(fp);
        return -1;
    }

    size_t r;
    while ((r = fread(buf + used, 1, cap - used - 1, fp)) > 0) {
        used += r;
        if (used + 1 >= cap) {
            cap *= 2;
            char *nb = realloc(buf, cap);
            if (!nb) {
                free(buf);
                pclose(fp);
                return -1;
            }
            buf = nb;
        }
    }
    pclose(fp);
    buf[used] = '\0';

    char *start = NULL;
    for (char *p = buf; *p; p++) {
        if (strncasecmp(p, "');
            if (gt)
                start = gt + 1;
            break;
        }
    }
    if (!start) {
        free(buf);
        return -1;
    }

    char *end = strcasestr(start, "");
    if (!end)
        end = start + strlen(start);

    size_t len = (size_t)(end - start);
    if (len >= outlen)
        len = outlen - 1;
    memcpy(out, start, len);
    out[len] = '\0';

    free(buf);
    return 0;
}

static int validate_title(const char *title)
{
    for (const char *p = title; *p; p++) {
        if (*p == '%' || *p == '$')
            return 0;
    }
    return 1;
}

static int validate_host(const char *host)
{
    static const char *shell_meta = ";&|`$(){}<>\n\r\\\"'*?[]#!~";
    for (const char *p = host; *p; p++) {
        if (strchr(shell_meta, *p))
            return 0;
    }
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

int main(void)
{
    setvbuf(stdout, NULL, _IONBF, 0);

    char host[256];

    printf("enter host: ");
    fflush(stdout);
    if (!fgets(host, sizeof host, stdin)) {
        printf("error\n");
        return 1;
    }
    host[strcspn(host, "\r\n")] = '\0';

    if (!validate_host(host)) {
        printf("hacking attempt detected\n");
        return 1;
    }

    char title[TITLE_MAX];
    if (fetch_title(host, title, sizeof title) != 0) {
        printf("error: could not fetch title\n");
        return 1;
    }
    printf("validating title: %s\n", title);

    fetching_animation();

    if (!validate_title(title)) {
        printf("hacking attempt detected\n");
        return 1;
    }
    printf("title secure\n");

    char fresh[TITLE_MAX];
    if (fetch_title(host, fresh, sizeof fresh) != 0) {
        printf("error\n");
        return 1;
    }
    
    printf("completed fetching: %s\n", fresh);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

include  include  include  include  include  define TITLE_MAX 512 define _GNU_SOURCE

**Expected:** The script's inputs and assumptions match the target.

### exploitation: fetch

Run the documented fetch script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define TITLE_MAX 512
#define _GNU_SOURCE

char flag[75] = {0};

static int fetch_title(const char *host, char *out, size_t outlen)
{
    char cmd[600];
    snprintf(cmd, sizeof cmd, "curl -s -L --max-time 10 http://%s 2>/dev/null", host);

    FILE *fp = popen(cmd, "r");
    if (!fp)
        return -1;

    size_t cap = 65536, used = 0;
    char *buf = malloc(cap);
    if (!buf) {
        pclose(fp);
        return -1;
    }

    size_t r;
    while ((r = fread(buf + used, 1, cap - used - 1, fp)) > 0) {
        used += r;
        if (used + 1 >= cap) {
            cap *= 2;
            char *nb = realloc(buf, cap);
            if (!nb) {
                free(buf);
                pclose(fp);
                return -1;
            }
            buf = nb;
        }
    }
    pclose(fp);
    buf[used] = '\0';

    char *start = NULL;
    for (char *p = buf; *p; p++) {
        if (strncasecmp(p, "');
            if (gt)
                start = gt + 1;
            break;
        }
    }
    if (!start) {
        free(buf);
        return -1;
    }

    char *end = strcasestr(start, "");
    if (!end)
        end = start + strlen(start);

    size_t len = (size_t)(end - start);
    if (len >= outlen)
        len = outlen - 1;
    memcpy(out, start, len);
    out[len] = '\0';

    free(buf);
    return 0;
}

static int validate_title(const char *title)
{
    for (const char *p = title; *p; p++) {
        if (*p == '%' || *p == '$')
            return 0;
    }
    return 1;
}

static int validate_host(const char *host)
{
    static const char *shell_meta = ";&|`$(){}<>\n\r\\\"'*?[]#!~1";
    for (const char *p = host; *p; p++) {
        if (strchr(shell_meta, *p))
            return 0;
    }
    static const char *bad_words[] = { "self", "file", NULL };
    for (int i = 0; bad_words[i] != NULL; i++) {
        if (strcasestr(host, bad_words[i]) != NULL)
            return 0;
    }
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
- Path: `Pwn/FaaS/src/title_fetch_v1.c`
- Commit: `1116819e74a78912a74a73a4dbbcfcf89be4ce05`
- URL: https://github.com/scriptCTF/scriptCTF2026-OfficialWriteups/blob/1116819e74a78912a74a73a4dbbcfcf89be4ce05/Pwn/FaaS/src/title_fetch_v1.c
- Source: https://github.com/scriptCTF/scriptCTF2026-OfficialWriteups/blob/1116819e74a78912a74a73a4dbbcfcf89be4ce05/Pwn/FaaS%201.5/src/title_fetch_v1_5.c
- Source: https://github.com/scriptCTF/scriptCTF2026-OfficialWriteups/blob/1116819e74a78912a74a73a4dbbcfcf89be4ce05/Pwn/FaaS%202/src/fetch.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
