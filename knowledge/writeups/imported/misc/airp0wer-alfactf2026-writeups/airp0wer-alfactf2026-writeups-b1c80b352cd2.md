# gzip

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-139049CAB141AFD5`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: backpack/files/backpack_398b99e/backpack/src/gzip.c
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/backpack/files/backpack_398b99e/backpack/src/gzip.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include "gzip.h" include  include  include

## Concept

include "gzip.h" include  include  include

## Objective

Use the documented gzip script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- gzip
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include "gzip.h" include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: gzip

Run the documented gzip script with challenge-specific values.

```c
#include "gzip.h"
#include 
#include 
#include 

const char *gzip_error_string(GzipError err) {
    switch (err) {
        case GZIP_OK:             return NULL;
        case GZIP_ERR_TOO_SHORT:  return "data too short";
        case GZIP_ERR_INVALID_ID1: return "Not a gzip file: invalid header: bad ID1";
        case GZIP_ERR_INVALID_ID2: return "Not a gzip file: invalid header: bad ID2";
        case GZIP_ERR_INVALID_CM: return "Bad gzip file: invalid header: bad CM";
        case GZIP_ERR_INVALID_FLG: return "Bad gzip file: invalid header: bad FLG";
        case GZIP_ERR_INVALID_XFL: return "Bad gzip file: invalid header: only fast compression";
        case GZIP_ERR_INVALID_OS: return "Bad gzip file: invalid header: not unix";
        case GZIP_ERR_PARSE_FAILED: return "parse failed";
        default:                  return "unknown error";
    }
}

static uint32_t read_le32(const unsigned char *data) {
    return (uint32_t)data[0] |
           ((uint32_t)data[1]  0) {
        size_t copy_len = count;
        if (copy_len >= out_size) {
            copy_len = out_size - 1;
        }
        memcpy(out, data + start, copy_len);
        out[copy_len] = '\0';
    }
    
    return 1;
}

GzipHeaderInfo inspect_gzip_header(const unsigned char *data, size_t len) {
    GzipHeaderInfo info;
    memset(&info, 0, sizeof(info));

    if (len data;
    stream.avail_out = (uInt)bound;

    int rc = deflate(&stream, Z_FINISH);
    if (rc != Z_STREAM_END) {
        fprintf(stderr, "gzip compression failed\n");
        deflateEnd(&stream);
        return 0;
    }

    output->len = stream.total_out;
    deflateEnd(&stream);
    return 1;
}

int gzip_decompress(const unsigned char *input, size_t input_len, Buffer *output) {
    z_stream stream;
    memset(&stream, 0, sizeof(stream));

    if (inflateInit2(&stream, 15 + 16) != Z_OK) {
        fprintf(stderr, "failed to initialize gzip decompressor\n");
        return 0;
    }

    stream.next_in = (Bytef *)input;
    stream.avail_in = (uInt)input_len;
    output->len = 0;

    int done = 0;
    while (!done) {
        if (!buffer_reserve(output, output->len + 4096)) {
            fprintf(stderr, "memory allocation failed\n");
            inflateEnd(&stream);
            return 0;
        }

        stream.next_out = output->data + output->len;
        stream.avail_out = (uInt)(output->cap - output->len);

        int rc = inflate(&stream, Z_NO_FLUSH);
        output->len = stream.total_out;

        switch (rc) {
            case Z_STREAM_END:
                done = 1;
                break;
            case Z_OK:
                break;
            default:
                fprintf(stderr, "ungzip failed\n");
                inflateEnd(&stream);
                return 0;
        }
    }

    inflateEnd(&stream);
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `backpack/files/backpack_398b99e/backpack/src/gzip.c`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/backpack/files/backpack_398b99e/backpack/src/gzip.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
