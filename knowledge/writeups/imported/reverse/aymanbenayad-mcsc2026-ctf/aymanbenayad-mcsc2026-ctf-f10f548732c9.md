# calls

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-65AC3D4804A77854`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: rev/calls/calls.c
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/rev/calls/calls.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

include  include "lot.h" include  include  include  include  include  include  include "chall.skel.h"

## Concept

include  include "lot.h" include  include  include  include  include  include  include "chall.skel.h"

## Objective

Use the documented calls script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- calls
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include "lot.h" include  include  include  include  include  include  include "chall.skel.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: calls

Run the documented calls script with challenge-specific values.

```c
#include 
#include "lot.h"
#include 
#include 
#include 
#include 
#include 
#include 
#include "chall.skel.h"

//dd if=/dev/urandom of=lot.bin bs=1M count=20
//xxd -i lot.bin > lot.h
//gcc -o calls calls.c \
    -static \
    -fstack-protector-all \
    -Wl,-z,relro,-z,now \
    -pie \
    -D_FORTIFY_SOURCE=2 \
    -O2 \
    -Wl,-Bstatic -lbpf -lelf -lz -lzstd \

//strip calls
static int libbpf_print_fn(enum libbpf_print_level level, const char *format, va_list args)
{
    return 0;
}

int load(void)
{
    struct chall_bpf *skel;
    int err;
    
    const uint32_t prime_offsets[52] = {
      2,   3,   5,   7,  11,  13,  17,  19,  23,  29,
     31,  37,  41,  43,  47,  53,  59,  61,  67,  71,
     73,  79,  83,  89,  97, 101, 103, 107, 109, 113,
    127, 131, 137, 139, 149, 151, 157, 163, 167, 173,
    179, 181, 191, 193, 197, 199, 211, 223, 227, 229,
    233, 239
    };

    const uint8_t DAT[240] = {
    0xf6, 0xe7, 0x13, 0xb8, 0xb7, 0xbd, 0xab, 0x6f, 0xfb, 0xa3, 0xbd, 0x8d,
    0xd9, 0x45, 0xaf, 0xb4, 0xa3, 0xee, 0xd8, 0x3a, 0xff, 0xbb, 0xb1, 0xb8,
    0xf5, 0xd0, 0xe2, 0xaf, 0xcf, 0xbe, 0xc0, 0xc9, 0xc6, 0xa5, 0xcd, 0xc3,
    0xd2, 0xbd, 0xd1, 0xb3, 0xb7, 0x20, 0xff, 0x7d, 0xf1, 0xef, 0xca, 0x58,
    0xb4, 0xd7, 0xc9, 0xbf, 0xc2, 0xe9, 0xc5, 0xd1, 0xdd, 0xf8, 0xc2, 0x12,
    0xa0, 0xfe, 0xd8, 0xcc, 0xfa, 0xde, 0xb3, 0xc0, 0xb5, 0xff, 0xa5, 0x6f,
    0xe8, 0x89, 0xb1, 0xe3, 0xfc, 0xcb, 0xbf, 0x1e, 0xc3, 0xd6, 0xbd, 0x59,
    0xb8, 0xa5, 0xc5, 0xcf, 0xc8, 0xe9, 0xd4, 0xd1, 0xa6, 0xd0, 0xeb, 0xa1,
    0xc5, 0xfc, 0xd8, 0xb7, 0xfc, 0xfd, 0xd6, 0x60, 0xa3, 0xf5, 0xc4, 0x6f,
    0xee, 0x1c, 0xde, 0xa9, 0xfc, 0x1d, 0xe8, 0xeb, 0xd5, 0xdc, 0xf5, 0xd6,
    0xff, 0xc6, 0xe1, 0xa9, 0xff, 0xba, 0xad, 0xef, 0xed, 0xdf, 0xb4, 0xe9,
    0xb6, 0xb8, 0xa7, 0xb6, 0xbd, 0xfe, 0xab, 0x9c, 0xbe, 0xd9, 0xb8, 0xd2,
    0xd8, 0xb8, 0xc6, 0xdb, 0xed, 0x9e, 0xdd, 0x78, 0xc4, 0xe9, 0xbf, 0xf3,
    0xe8, 0x7d, 0xef, 0xf0, 0xc4, 0xa8, 0xfa, 0x30, 0xc4, 0xb9, 0xfc, 0x59,
    0xcb, 0xaf, 0xb8, 0xc9, 0xec, 0xdc, 0xa2, 0xa1, 0xfa, 0xd6, 0xaf, 0xb7,
    0xcc, 0xcb, 0xf2, 0xf8, 0xd9, 0xf4, 0xa0, 0xf8, 0xe5, 0xbe, 0xf0, 0x5e,
    0xec, 0xbb, 0xf4, 0xb7, 0xac, 0x5a, 0xf4, 0x38, 0xb1, 0xc1, 0xfb, 0xc7,
    0xa7, 0xd1, 0xde, 0xb2, 0xd0, 0xb8, 0xfe, 0x49, 0xf1, 0xbd, 0xdb, 0xd1,
    0xe2, 0xc5, 0xde, 0xe2, 0xc5, 0xce, 0xfd, 0x10, 0xb9, 0xde, 0xa3, 0xff,
    0xde, 0xd8, 0xd4, 0xde, 0xe1, 0xcd, 0xde, 0xe4, 0xbc, 0xb5, 0xfd, 0x87,
};

    libbpf_set_print(libbpf_print_fn);

    skel = chall_bpf__open();
    if (!skel) {
        return 1;
    }
    
    err = chall_bpf__load(skel);
    if (err) {
        return 1;
    }

    uint32_t zero = 0;
    uint32_t pid = getpid();
    uint16_t fixed_key_val = 0xFAAA;
    int map_fd_filter = bpf_map__fd(skel->maps.filter_map);
    int map_fd_idx = bpf_map__fd(skel->maps.idx_map);
    int map_fd_fixed = bpf_map__fd(skel->maps.fixed_key_map);
    bpf_map_update_elem(map_fd_filter, &zero, &pid, BPF_ANY);
    bpf_map_update_elem(map_fd_idx, &zero, &zero, BPF_ANY);
    bpf_map_update_elem(map_fd_fixed, &zero, &fixed_key_val, BPF_ANY);
    
    err = chall_bpf__attach(skel);
    if (err) {
        goto cleanup;
    }

    for (int i = 0; i  100) {
        a = b * 3;
    } else {
        a = b - 5;
    }
}

void useless_cleanup(int a) {
    if (a == 0xDEAD) printf("");
}

void check_version(int magic_val) {
    if (magic_val == 0xAA) {
        useless_cleanup(1); 
    }
    load(); 
    useless_init(1, 0);
}

int main(int argc, char **argv)
{
    time_t now = time(NULL);
    pid_t pid = getpid();
    srand((unsigned int)(now ^ pid));

    char *junk_buf = malloc(512);
    if (junk_buf) {
        char *path = getenv("PATH");
        if (path) {
            snprintf(junk_buf, 512, "%s", path);
        }
        
        if (access("/dev/null", W_OK) == 0) {
            junk_buf[0] = (char)(rand() % 255);
        }
        
        free(junk_buf);
    }
    (void)lot_bin[0];
    check_version(0xAA);
    getuid();
    sysconf(_SC_PAGESIZE);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `rev/calls/calls.c`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/rev/calls/calls.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
