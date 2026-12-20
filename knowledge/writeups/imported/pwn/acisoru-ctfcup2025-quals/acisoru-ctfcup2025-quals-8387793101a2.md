# dev

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8B80FB98CA15092`
> Repository: acisoru/ctfcup2025-quals
> Original path: tasks/pwn/bad_parser/dev/main.c
> Source: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/pwn/bad_parser/dev/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfcup 2025 Quals
**Difficulty:** 

## Description

include  include  include  include  include  include  include  define STDIN_FD 0 define STDOUT_FD 1

## Concept

include  include  include  include  include  include  include  define STDIN_FD 0 define STDOUT_FD 1

## Objective

Use the documented dev script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- dev
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  define STDIN_FD 0 define STDOUT_FD 1

**Expected:** The script's inputs and assumptions match the target.

### exploitation: dev

Run the documented dev script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

#include 

#define STDIN_FD 0
#define STDOUT_FD 1

// Custom byte swap implementations
static inline uint32_t _bswap32(uint32_t val) {
    return ((val & 0xFF000000) >> 24) |
           ((val & 0x00FF0000) >> 8)  |
           ((val & 0x0000FF00) > 56) |
           ((val & 0x00FF000000000000ULL) >> 40) |
           ((val & 0x0000FF0000000000ULL) >> 24) |
           ((val & 0x000000FF00000000ULL) >> 8)  |
           ((val & 0x00000000FF000000ULL)  ");
}

void sanitize(char* buf, int len) {
    if (buf == NULL) {
        return;
    }
    
    for (int i = 0; i ' || 
            buf[i] == '|' || buf[i] == '\n' || buf[i] == '\r' ||
            buf[i] == '\t' || buf[i] == ' ') {
                buf[i] = '_';
        }
    }
}

int upload_binary() {
    printf("[?] Enter binary name: ");
    
    char name[16];
    memset(name, 0x0, 16);
    int nbytes = read_into_buffer(name, 15);

    if (nbytes == 1 && name[0] == '\n') {
        return -1;
    } else if (name[nbytes - 1] == '\n') {
        name[nbytes - 1] = '\0';
    }

    sanitize(name, strnlen(name, 15));

    char upload_path[32];
    memset(upload_path, 0x0, 32);

    strcpy(upload_path, "/tmp/");
    strcat(upload_path, name);

    FILE *fp = fopen(upload_path, "wb");
    if (fp == NULL) {
        puts("[!] Failed to open file");
        return -1;
    }

    printf("[?] Enter binary size: ");
    uint32_t size = read_integer();
    
    if (size  MAX_FILE_SIZE) {
        puts("[!] Invalid size");
        return -1;
    }

    void *buf = malloc(size);
    if (buf == NULL) {
        puts("[!] Failed to allocate memory");
        return -1;
    }

    printf("[?] Enter file data (binary): ");

    nbytes = read_into_buffer(buf, size);

    if (nbytes != -1) {
        while (nbytes != size) {
            int tmp = read_into_buffer(&buf[nbytes], size - nbytes);
            if (tmp == -1)
                break;
            else
                nbytes += tmp;
        }
    } else {
        puts("[!] Failed to read into buffer");
        fclose(fp);
        free(buf);
        return -1;
    }

    if (nbytes != size) {
        puts("[!] Failed to read all data");
        fclose(fp);
        free(buf);
        return -1;
    }

    size_t written = fwrite(buf, 1, nbytes, fp);
    if (written != nbytes) {
        puts("[!] Failed to write file");
        fclose(fp);
        free(buf);
        return -1;
    }

    fclose(fp);
    free(buf);

    printf("[+] Binary uploaded! Name: %s\n", name);
    return 0;
}

int check_file_size(const char* filepath) {
    if (filepath == NULL) {
        puts("[-] Invalid file path");
        return -1;
    }
    
    FILE *fp = fopen(filepath, "rb");
    if (fp == NULL) {
        puts("[-] Failed to open file");
        return -1;
    }
    
    if (fseek(fp, 0, SEEK_END) != 0) {
        puts("[-] Failed to seek to end of file");
        fclose(fp);
        return -1;
    }
    
    long file_size = ftell(fp);
    if (file_size  MAX_PARSING_SIZE) {
        puts("[-] File size error!");
        return -1;
    }
    
    return 0;
}

static inline uint32_t read32le(FILE* fp) {
    uint32_t val;
    fread(&val, 1, sizeof(uint32_t), fp);
    total_readed_bytes += sizeof(uint32_t);
    return _bswap32(val);
}

static inline uint64_t read64le(FILE* fp) {
    uint64_t val;
    fread(&val, 1, sizeof(uint64_t), fp);
    total_readed_bytes += sizeof(uint64_t);
    return _bswap64(val);
}

static inline void read_entry(uint64_t* val1, uint32_t* val2, FILE* fp, uint8_t flg) {
    uint32_t t1, t2;
    fread(&t1, 1, sizeof(uint32_t), fp);
    fread(&t2, 1, sizeof(uint32_t), fp);
    total_readed_bytes += 8;

    t1 = _bswap32(t1);
    t2 = _bswap32(t2);
    
    // printf("[DEBUG] read_entry: t1=0x%x, t2=0x%x, flg=%d\n", t1, t2, flg);

    if (t1 == 1) {
        uint64_t val64;
        fread(&val64, 1, sizeof(uint64_t), fp);
        total_readed_bytes += sizeof(uint64_t);
        *val1 = _bswap64(val64);
        *val2 = t2;
        // printf("[DEBUG] read_entry: 64-bit mode, val1=0x%llx, val2=0x%x\n", *val1, *val2);

        if (flg) {
            // printf("[DEBUG] read_entry: seeking forward by %llu bytes\n", *val1 - 16);
            fseek(fp, *val1 - 16, SEEK_CUR);
            total_readed_bytes = total_readed_bytes - 16 + *val1;
        }
    } else {
        *val1 = t1;
        *val2 = t2;
        // printf("[DEBUG] read_entry: 32-bit mode, val1=0x%llx, val2=0x%x\n", *val1, *val2);

        if (flg) {
            // printf("[DEBUG] read_entry: seeking forward by %llu bytes\n", *val1 - 8);
            fseek(fp, *val1 - 8, SEEK_CUR);
            total_readed_bytes = total_readed_bytes - 8 + *val1;
        }
    }
}

// Optimized helper function to read two 32-bit values and conditionally read 64-bit value
static inline void read_conditional_64bit(uint64_t* t64, uint32_t* t32, FILE* fp) {
    uint32_t val1, val2;
    fread(&val1, 1, sizeof(uint32_t), fp);
    fread(&val2, 1, sizeof(uint32_t), fp);
    total_readed_bytes += 8;

    val1 = _bswap32(val1);
    val2 = _bswap32(val2);
    
    // printf("[DEBUG] read_conditional_64bit: val1=0x%x, val2=0x%x\n", val1, val2);

    if (val1 == 1) {
        uint64_t val64;
        fread(&val64, 1, sizeof(uint64_t), fp);
        total_readed_bytes += sizeof(uint64_t);
        *t64 = _bswap64(val64);
        // printf("[DEBUG] read_conditional_64bit: 64-bit mode, t64=0x%llx\n", *t64);
    } else {
        *t64 = val1;
        // printf("[DEBUG] read_conditional_64bit: 32-bit mode, t64=0x%llx\n", *t64);
    }
    *t32 = val2;
    // printf("[DEBUG] read_conditional_64bit: final t64=0x%llx, t32=0x%x\n", *t64, *t32);
}

// Optimized function to read multiple entries in sequence
static inline void read_multiple_entries(uint64_t* t64, uint32_t* t32, FILE* fp, int count) {
    // printf("[DEBUG] read_multiple_entries: reading %d entries\n", count);
    for (int i = 0; i  0) {
        // printf("[DEBUG] Processing %u samples...\n", samples_cnt);
        
        // Validate sample count to prevent excessive memory allocation
        if (samples_cnt > MAX_PARSING_SIZE / sizeof(uint32_t)) {
            puts("[-] Too many samples");
            fclose(fp);
            return -1;
        }
        
        // printf("[DEBUG] Allocating memory for %u samples (%u bytes)...\n", samples_cnt, samples_cnt * sizeof(uint32_t));
        pSamplesBuf32 = (uint32_t*) malloc(samples_cnt * sizeof(uint32_t));
        if (pSamplesBuf32 == NULL) {
            puts("[-] Failed to allocate memory for samples");
            fclose(fp);
            return -1;
        }

        // Optimized reading with batch fread
        // printf("[DEBUG] Reading sample data from file...\n");
        if (fread(pSamplesBuf32, sizeof(uint32_t), samples_cnt, fp) != samples_cnt) {
            puts("[-] Failed to read samples");
            free(pSamplesBuf32);
            fclose(fp);
            return -1;
        }
        
        total_readed_bytes += samples_cnt * sizeof(uint32_t);
        // printf("[DEBUG] After reading samples - total_readed: %d\n", total_readed_bytes);
        
        // Find max size with optimized loop
        // printf("[DEBUG] Processing samples and finding max size...\n");
        for (uint32_t i = 0; i  MAX_PARSING_SIZE) ? MAX_PARSING_SIZE : file_size - total_readed_bytes, fp);
    uint32_t remaining_size = file_size - total_readed_bytes;
    // printf("[DEBUG] Read %u bytes into output buffer\n", remaining_size);

    // printf("[DEBUG] Appending metadata to output buffer...\n");
    // printf("[DEBUG] Appending max_size: 0x%x\n", max_size);
    memcpy(&out_buffer[remaining_size], &max_size, sizeof(uint32_t));
    remaining_size += sizeof(uint32_t);
    
    // printf("[DEBUG] Appending samples_cnt: %u\n", samples_cnt);
    memcpy(&out_buffer[remaining_size], &samples_cnt, sizeof(uint32_t));
    remaining_size += sizeof(uint32_t);
    
    if (samples_cnt != 0 && pSamplesBuf32 != NULL) {
        // printf("[DEBUG] Appending %u samples to output buffer...\n", samples_cnt);
        memcpy(&out_buffer[remaining_size], pSamplesBuf32, samples_cnt * sizeof(uint32_t));
        remaining_size += samples_cnt * sizeof(uint32_t);
    }
    
    // printf("[DEBUG] Final output buffer size: %u bytes\n", remaining_size);
    // printf("[DEBUG] Opening output file: %s\n", out_file);
    
    FILE* fp_out = fopen(out_file, "wb");
    
    if (fp_out != NULL) {
        // printf("[DEBUG] Writing %u bytes to output file...\n", remaining_size);
        fwrite(out_buffer, 1, remaining_size, fp_out);
        // printf("[DEBUG] Successfully wrote output file\n");
    } else {
        // printf("[DEBUG] Failed to open output file\n");
    }
    
    // Cleanup
    // printf("[DEBUG] Cleaning up resources...\n");
    fclose(fp);
    if (fp_out != NULL) {
        fclose(fp_out);
    }

    puts("[!] Sending file data");

    uint64_t sended_bytes = 0;
    while (sended_bytes  0 && outname[nbytes - 1] == '\n') {
        outname[nbytes - 1] = '\0';
    }

    sanitize(outname, strnlen(outname, 15));

    char outfile_path[32];  
    memset(outfile_path, 0x0, 32);

    strcpy(outfile_path, "/tmp/");
    strcat(outfile_path, outname);

    return do_parse(filepath, outfile_path);
}

// 1. TOCTOU to change file size
// 2. binary praser error when size it too big
// 3. mmap ptr - libc ptr diff is contant
// 4. overwrite GOT inside libc

int main() {
    setup();
    int cycles = 0;

    while (1) {
        cycles++;
        if (cycles > 25 )
            break; // avoid infinite loop

        print_menu();
        int option = read_integer();
        
        switch (option) {
            case 1:
                upload_binary();
                break;
            case 2:
                parse_binary();
                break;
            case 3:
                exit(0);
                break;
            default:
                puts("[-] invalid option");
                break;
        }
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/ctfcup2025-quals`
- Path: `tasks/pwn/bad_parser/dev/main.c`
- Commit: `299f6cbd94b6f094eb4c8323d306c7478fdb799a`
- URL: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/pwn/bad_parser/dev/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
