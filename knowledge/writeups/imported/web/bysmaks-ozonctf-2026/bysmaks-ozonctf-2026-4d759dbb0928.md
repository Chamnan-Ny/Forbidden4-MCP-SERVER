# assets

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-659B04BC30CA6130`
> Repository: bysmaks/OzonCTF-2026
> Original path: web/babel_forge/deploy/native/assets.c
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/web/babel_forge/deploy/native/assets.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

include "assets.h" include  include  include  include

## Concept

include "assets.h" include  include  include  include

## Objective

Use the documented assets script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- assets
- web_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

include "assets.h" include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: assets

Run the documented assets script with challenge-specific values.

```c
#include "assets.h"

#include 
#include 
#include 
#include 

struct Header {
    char magic[4];
    uint32_t blob_len;
    uint32_t name_off;
    uint32_t source_off;
};

static int read_file(const char *path, unsigned char **out, size_t *out_len) {
    FILE *fp = fopen(path, "rb");
    if (!fp) {
        return -1;
    }

    if (fseek(fp, 0, SEEK_END) != 0) {
        fclose(fp);
        return -1;
    }

    long size = ftell(fp);
    if (size  data_len) {
        free(data);
        return -4;
    }

    if (hdr.name_off >= hdr.blob_len || hdr.source_off >= hdr.blob_len) {
        free(data);
        return -5;
    }

    const unsigned char *blob = data + sizeof(struct Header);
    uint16_t name_off16 = (uint16_t) hdr.name_off;
    uint16_t source_off16 = (uint16_t) hdr.source_off;

    const char *name = (const char *) (blob + name_off16);
    const char *source = (const char *) (blob + source_off16);

    size_t name_len = strnlen(name, hdr.blob_len - name_off16);
    size_t source_len = strnlen(source, hdr.blob_len - source_off16);

    if (name_len + 1 > name_cap || source_len + 1 > source_cap) {
        free(data);
        return -6;
    }

    memcpy(name_out, name, name_len);
    name_out[name_len] = '\0';
    memcpy(source_out, source, source_len);
    source_out[source_len] = '\0';

    free(data);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `web/babel_forge/deploy/native/assets.c`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/web/babel_forge/deploy/native/assets.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
