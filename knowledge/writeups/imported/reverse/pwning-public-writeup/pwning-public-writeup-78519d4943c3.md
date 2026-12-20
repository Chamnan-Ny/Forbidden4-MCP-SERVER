# rfm - Pwn, 805 points (5 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-27FDDFC2B4ADB264`
> Repository: pwning/public-writeup
> Original path: codegate2024/pwn_rfm/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2024/pwn_rfm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Codegate 2024
**Difficulty:** 

## Description

rfm is a forking socket server, although it calls exec to re-execute the binary for each connection. It implements a file management service (like an FTP server) using a custom binary protocol and an in-memory filesystem. File entries are stored using the following structure: The type of contents depends on the dtype: it is a myfs_leaf * for regular files, myfs_entry * for directories (forming a linked list of directory contents), and char * for symlinks. myfs_leaf functions like an inode, and looks like this: The binary protocol is a simple TLV (type-length-value) protocol, which supports several operations: 2: allocate a temporary buffer to prepare for a future file write 0: write file: mu

## Concept

rfm is a forking socket server, although it calls exec to re-execute the binary for each connection. It implements a file management service (like an FTP server) using a custom binary protocol and an in-memory filesystem. File entries are stored using the following structure: The type of contents depends on the dtype: it is a myfs_leaf * for regular files, myfs_entry * for directories (forming a linked list of directory contents), and char * for symlinks. myfs_leaf functions like an inode, and looks like this: The binary protocol is a simple TLV (type-length-value) protocol, which supports several operations: 2: allocate a temporary buffer to prepare for a future file write 0: write file: mu

## Objective

Reproduce the documented solution for rfm - Pwn, 805 points (5 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing
- Reversing (command 2)

## Tools

netcat, file

## Phases

### analysis: Reversing

rfm is a forking socket server, although it calls exec to re-execute the binary for each connection. It implements a file management service (like an FTP server) using a custom binary protocol and an in-memory filesystem. File entries are stored using the following structure: The type of contents depends on the dtype: it is a myfs_leaf * for regular files, myfs_entry * for directories (forming a linked list of directory contents), and char * for symlinks. myfs_leaf functions like an inode, and l

```c
struct myfs_entry {
    int id;         // incrementing id
    int leaf_id;    // id for the leaf structure, if present
    int _0;         // always set to zero
    int refcount;   // reference count
    int dtype;      // object type: 0 = regular file, 1 = directory, 2 = symlink
    char * fullpath;// full path from root to this file
    char * name_in_parent; // name of this entry in the parent directory
    void * contents;  // type depends on dtype
    struct myfs_entry * parent; // parent directory, or NULL for root
    struct myfs_entry * next;   // sibling objects in the parent directory
    struct myfs_entry * prev;
};
```

### analysis: Reversing (command 2)

rfm is a forking socket server, although it calls exec to re-execute the binary for each connection. It implements a file management service (like an FTP server) using a custom binary protocol and an in-memory filesystem. File entries are stored using the following structure: The type of contents depends on the dtype: it is a myfs_leaf * for regular files, myfs_entry * for directories (forming a linked list of directory contents), and char * for symlinks. myfs_leaf functions like an inode, and l

```c
struct myfs_leaf {
    int leaf_id;    // random ID for this leaf (like inode id)
    int refcount;   // reference count for this leaf structure
    int field2_0x8; // unused/unknown field
    time_t ctime;   // timestamps for these contents
    time_t mtime;
    time_t atime;
    struct data_buf {
        char * buf; // buffer pointer, points to data.data for an inline buffer
        ulong size; // size of the actual data
        union {
            struct {
                void * buf2; // pointer to out-of-line data
                ulong capacity; // capacity of out-of-line data
            };
            char data[16]; // in-line data, if size <= 0x10
        } data;
    } dbuf;
    struct myfs_leaf * next; // linked list of leaf structures
    struct myfs_leaf * prev;
};
```

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2024/pwn_rfm/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2024/pwn_rfm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
