# log

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CD9ABD996751DD5`
> Repository: infobahnctf/CTF-2025
> Original path: pwn/pwnset/challenge/log.c
> Source: https://github.com/infobahnctf/CTF-2025/blob/4fd49c2a87ef83fbb19d5eb674b149c99a43122d/pwn/pwnset/challenge/log.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** CTF 2025
**Difficulty:** 

## Description

include  include  include  include  include  include  include

## Concept

include  include  include  include  include  include  include

## Objective

Use the documented log script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- log
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: log

Run the documented log script with challenge-specific values.

```c
// log.c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

void* cleaner(void* s, int c, size_t n) {
    openlog("cleaner_wrapper", LOG_PID, LOG_USER);
    syslog(LOG_INFO, "ACTION: Clearing %zu bytes at address %p", n, s);
    closelog();
    return memset(s, c, n);
}

long long convert(char* age) {
    errno = 0;
    long long ll_age;
    char *endptr;
    ll_age = strtoull(age, &endptr, 10);
    if (errno == ERANGE) {
        printf("Error.");
    } else if (*endptr != '\0') {
        printf("Error!");
    }
    return ll_age;
}

char age[16];

int main(int argc, char *argv[]) {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);

    char username[1000];
    void* (*cleaner_ptr)(void*, int, size_t) = cleaner;
    cleaner_ptr(username, 0, sizeof(username));

    char *cli_username = NULL;
    char *cli_age = NULL;
    int opt;

    while ((opt = getopt(argc, argv, "u:a:")) != -1) {
        switch (opt) {
        case 'u':
            cli_username = optarg;
            break;
        case 'a':
            cli_age = optarg;
            break;
        default:
            fprintf(stderr, "Usage: %s -u username -a age\n", argv[0]);
            return 1;
        }
    }

    if (!cli_username || !cli_age) {
        fprintf(stderr, "Usage: %s -u username -a age\n", argv[0]);
        return 1;
    }

    strncpy(username, cli_username, sizeof(username) - 1);
    username[sizeof(username) - 1] = '\0';

    regex_t regex_obj;
    int ret = regcomp(&regex_obj, "^[[:print:]]+$", REG_EXTENDED);
    if (ret) {
        printf("Error: Could not compile regex.\n");
        return 1;
    }

    ret = regexec(&regex_obj, username, 0, NULL, 0);
    if (ret == REG_NOMATCH) {
        printf("Error: Username contains non-printable characters.\n");
        regfree(&regex_obj);
        return 1;
    } else if (ret != 0) {
        printf("Error: Regex match failed.\n");
        regfree(&regex_obj);
        return 1;
    }
    regfree(&regex_obj);

    strncpy(age, cli_age, sizeof(age) - 1);
    age[sizeof(age) - 1] = '\0';

    openlog("chall", LOG_PID, LOG_USER);
    long long ll_age;
    ll_age = convert(age);
    char *log = (char *)malloc(1100 * sizeof(char));
    if (!log) {
        perror("malloc");
        closelog();
        return 1;
    }

    snprintf(log, 1030, "{'username':'%s','age':%lld}", username, ll_age);
    syslog(5, log);

    free(log);
    closelog();
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `infobahnctf/CTF-2025`
- Path: `pwn/pwnset/challenge/log.c`
- Commit: `4fd49c2a87ef83fbb19d5eb674b149c99a43122d`
- URL: https://github.com/infobahnctf/CTF-2025/blob/4fd49c2a87ef83fbb19d5eb674b149c99a43122d/pwn/pwnset/challenge/log.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
