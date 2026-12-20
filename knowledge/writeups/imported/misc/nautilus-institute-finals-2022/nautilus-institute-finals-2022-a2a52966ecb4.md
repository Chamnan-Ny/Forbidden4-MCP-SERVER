# cookies

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5982D96A6E8BCCCD`
> Repository: Nautilus-Institute/finals-2022
> Original path: router-pi/src/cookies.c
> Source: https://github.com/Nautilus-Institute/finals-2022/blob/105a488841f4a22d3eef023622a3e2521923569d/router-pi/src/cookies.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Finals 2022
**Difficulty:** 

## Description

include  include  include  include  include "cookies.h" define MAXCOOKIES 64

## Concept

include  include  include  include  include "cookies.h" define MAXCOOKIES 64

## Objective

Use the documented cookies script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- cookies
- miscellaneous

## Tools

strings

## Phases

### analysis: Review the documented script

include  include  include  include  include "cookies.h" define MAXCOOKIES 64

**Expected:** The script's inputs and assumptions match the target.

### exploitation: cookies

Run the documented cookies script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#include "cookies.h"

// TODO: Support multi-user instances

#define MAXCOOKIES 64

cookie_t cookies[MAXCOOKIES] = { {0, 0} };
int cookie_index = 0;

void add_cookie(const char* name, const char* value)
{
    cookies[cookie_index].name = strdup(name);
    cookies[cookie_index].value = strdup(value);
    cookie_index++;
}

char* get_setcookie()
{
    char* buf = malloc(65536);
    memset(buf, 0, 65536);
    for (int i = 0; i name, "cookie")) {
            // found it!
            char* value = strdup(h->value);
            char* a = strtok(value, ";");
            while (a != NULL) {
                // remove prefixing spaces
                char *p = a;
                while (*p == ' ') {
                    ++p;
                }
                if (!strncmp(p, name, strlen(name))
                        && p[strlen(name)] == '=') {
                    char* b = strdup(p + strlen(name) + 1);
                    free(value);
                    return b;
                }
                a = strtok(NULL, ";");
            }
            free(value);
        }
    }
    return NULL;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2022`
- Path: `router-pi/src/cookies.c`
- Commit: `105a488841f4a22d3eef023622a3e2521923569d`
- URL: https://github.com/Nautilus-Institute/finals-2022/blob/105a488841f4a22d3eef023622a3e2521923569d/router-pi/src/cookies.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
