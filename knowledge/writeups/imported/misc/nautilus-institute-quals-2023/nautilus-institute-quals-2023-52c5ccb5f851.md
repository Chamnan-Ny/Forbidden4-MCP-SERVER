# verify

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FC7CFB65642CC5FB`
> Repository: Nautilus-Institute/quals-2023
> Original path: seedling/src/verify.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/seedling/src/verify.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Quals 2023
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include "sha256.c" define VERIFY 1 define DEBUG 0 define ALARM_SECONDS 50 if DEBUG define dprintf printf else define dprintf(...) ; endif define SHA256_HEX_LEN (SHA256_BLOCK_SIZE*2)

## Concept

include  include  include  include  include  include  include  include "sha256.c" define VERIFY 1 define DEBUG 0 define ALARM_SECONDS 50 if DEBUG define dprintf printf else define dprintf(...) ; endif define SHA256_HEX_LEN (SHA256_BLOCK_SIZE*2)

## Objective

Use the documented verify script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- verify
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include "sha256.c" define VERIFY 1 define DEBUG 0 define ALARM_SECONDS 50 if DEBUG define dprintf printf else define dprintf(...) ; endif define SHA256_HEX_LEN (SHA256_BLOCK_SIZE*2)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include "sha256.c"

#define VERIFY 1
#define DEBUG 0

#define ALARM_SECONDS 50

#if DEBUG
#define dprintf printf
#else
#define dprintf(...) ;
#endif

#define SHA256_HEX_LEN (SHA256_BLOCK_SIZE*2)

void fail() {
    puts("VERIFICATION FAILED");
    fflush(stdout);
    exit(1);
    abort();
    while(1){};
}

uint8_t from_hex_nibble(char c) {
    if (c >= '0' && c = 'a' && c > 4);
    hex[1] = to_hex_nibble(v&0xf);
}

__attribute__((noinline)) char* hash_to_hex(uint8_t* hash) {
    char* hex = calloc(SHA256_HEX_LEN+8, 1);
    assert(hex);
    for (size_t i=0; i/2 HASH_BUFF_SIZE)
            to_read = HASH_BUFF_SIZE;

        size_t nr = fread_or_fail(hash_buff, 1, to_read, f);
        if (nr != to_read) {
            puts("Error: Could not read all data from file");
            fail();
        }
        sha256_update(&ctx, hash_buff, nr);

        assert(nr e_ident[EI_MAG0] != ELFMAG0
        || hdr->e_ident[EI_MAG1] != ELFMAG1
        || hdr->e_ident[EI_MAG2] != ELFMAG2
        || hdr->e_ident[EI_MAG3] != ELFMAG3) {
        puts("Error: Not an elf");
        fail();
    }
    if (hdr->e_ident[EI_CLASS] != ELFCLASS64) {
        puts("Error: Only 64bit allowed");
        fail();
    }
    if (hdr->e_ehsize != hdr_len) {
        puts("Error: Bad header size");
        fail();
    }

    Elf64_Phdr* phdr;

    if (hdr->e_phentsize != sizeof(Elf64_Phdr) || hdr->e_phnum > PN_XNUM) {
        puts("Error: Bad header size");
        fail();
    }

    const size_t phdr_len = sizeof(Elf64_Phdr) * hdr->e_phnum;

    uint8_t* phdr_hash = hash_from_file(f, hdr->e_phoff, phdr_len, get_salt("phdrs", hf, 0));
    dprintf("Elf Progam Header hash = %s\n", hash_to_hex(phdr_hash));
    if (!check_next_hash(phdr_hash, hf, 1)) {
        fail();
    }

    if (hdr->e_shentsize != sizeof(Elf64_Shdr) || hdr->e_shnum > SHN_LORESERVE) {
        puts("Error: Bad header size");
        fail();
    }

    const size_t shdr_len = sizeof(Elf64_Shdr) * hdr->e_shnum;

    uint8_t* shdr_hash = hash_from_file(f, hdr->e_shoff, shdr_len, get_salt("shdrs", hf, 0));

    dprintf("Elf Section Header hash = %s\n", hash_to_hex(shdr_hash));
    if (!check_next_hash(shdr_hash, hf, 1)) {
        fail();
    }

    Elf64_Shdr* shdr = calloc(hdr->e_shnum+1, sizeof(Elf64_Shdr));
    do_seek(f, hdr->e_shoff);
    fread_or_fail(shdr, sizeof(Elf64_Shdr), hdr->e_shnum, f);

    for (size_t i=0; ie_shnum; i++) {
        size_t start = shdr[i].sh_offset;
        size_t size = shdr[i].sh_size;
        if (shdr[i].sh_type == SHT_NOBITS) {

        } else if (i+1 e_shnum) {
            size_t nsize = shdr[i+1].sh_offset - start;
            //printf("(%lx) %lx vs %lx\n", shdr[i+1].sh_offset, size, nsize);
            assert(nsize >= size);
            size = nsize;
        }
        dprintf("Checking section header 0x%0lx (%lx+%lx->%lx)\n",
            i, start, size, start+size);
        uint8_t* sec_hash = hash_from_file(f, start, size, get_salt("s", hf, i));
        dprintf("Section 0x%02lx hash = %s\n", i, hash_to_hex(sec_hash));
        if (!check_next_hash(sec_hash, hf,0)) {
            //printf("Failed to verify section #%lu\n", i);
            fail();
        }
    }
}

void load_key(FILE* f) {
    key_data = calloc(KEY_LEN+32,1);
    assert(key_data);
    size_t nr = fread(key_data, 1, KEY_LEN, f);
    if (nr != KEY_LEN) {
        puts("Error: Unable to read all of key");
        fail();
    }
}

char* save_hashes() {
    char buf[64] = {0};
    puts("Enter number of hashes (max 48)");
    fgets(buf, 32, stdin);
    uint16_t num_hashes = atoi(buf);
    if (num_hashes> 48) {
        puts("Too many hashes! Take it easy");
        exit(0);
        abort();
        return NULL;
    }

    char tmp_name[32] = {0};
    strncpy(tmp_name, "/tmp/hashXXXXXX", 32);
    int hash_fd = mkstemp(tmp_name);
    FILE* f = fdopen(hash_fd, "w");
    char* hash_path = strdup(tmp_name);

    puts("Send your hashes (index:hash)");

    char* data = calloc(0x1000,1);
    for (size_t i=0; i 0x4000) {
        puts("Bad Size!");
        exit(0);
        abort();
        return NULL;
    }

    char tmp_name[32] = {0};
    strncpy(tmp_name, "/tmp/binXXXXXX", 32);
    int bin_fd = mkstemp(tmp_name);
    FILE* f = fdopen(bin_fd, "w");
    char* bin_path = strdup(tmp_name);

    puts("Send me the goods:");

    uint8_t* data = calloc(0x2000,1);
    size_t amt_read = 0;
    while (amt_read  [binary] [hashes]");
        exit(1);
    }

    char* bin_path = NULL;
    if (argc < 3) {
        bin_path = save_binary();
    } else {
        bin_path = strdup(argv[2]);
    }

    FILE* bin = fopen(bin_path, "r");
    if (bin == NULL) {
        printf("Unable to open binary %s\n", bin_path);
        fail();
    }

    char* hash_path = NULL;
    if (argc < 4) {
        hash_path = save_hashes();
    } else {
        hash_path = strdup(argv[3]);
    }

#if VERIFY
    FILE* hashes = fopen(hash_path, "r");
#else
    FILE* hashes = fopen(hash_path, "w");
#endif
    if (hashes == NULL) {
        printf("Unable to open hashes %s\n", hash_path);
        fail();
    }

    FILE* key = fopen(argv[1], "r");
    if (hashes == NULL) {
        printf("Unable to open key %s\n", argv[1]);
        fail();
    }

    load_key(key);
    fclose(key);

    puts("Verifying binary...");
    verify_binary(bin, hashes);

#if VERIFY
#else
#endif
    fclose(bin);
    fclose(hashes);

    char* args[] = {bin_path, NULL};
    puts("Successfully verified binary!");
    execve(bin_path, args, NULL);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `seedling/src/verify.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/seedling/src/verify.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
