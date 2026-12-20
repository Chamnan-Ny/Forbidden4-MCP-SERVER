# pwn100 secret holder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-903E327503F3769C`
> Repository: pwning/public-writeup
> Original path: hitcon2016/pwn100-secret-holder/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/pwn100-secret-holder/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Hitcon 2016
**Difficulty:** 

## Description

Break the Secret Holder and find the secret. nc {target_ip} 5566 (link to binary)

## Concept

Break the Secret Holder and find the secret. nc {target_ip} 5566 (link to binary)

## Objective

Reproduce the documented solution for pwn100 secret holder and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing
- Exploit
- Exploit (command 2)
- Exploit (command 3)

## Tools

netcat

## Phases

### analysis: Reversing

Since the code was pretty simple, I'll just give an approximate decompilation with some details omitted here:

```c
char *g_big_secret;
char *g_huge_secret;
char *g_small_secret;
int g_have_big_secret;
int g_have_huge_secret;
int g_have_small_secret;

void keep_secret() {
  int type = read_choice();
  switch (type) {
    case SMALL:
      if (!g_have_small_secret) {
        g_have_small_secret = calloc(1, 40);
        g_have_small_secret = 1;
        read(0, g_have_small_secret, 40);
      }
     case HUGE:
        // same as above with size 400000
     case BIG:
        // same as above with size 4000
  }
}

void renew_secret() {
  int type = read_choice();
  switch (type) {
    case SMALL:
      if (g_have_small_secret) {
        read(0, g_have_small_secret, 40);
      }
     case HUGE:
        // same as above with size 400000
     case BIG:
        // same as above with size 4000
  }
}

void wipe_secret() {
  int type = read_choice();
  switch (type) {
    case SMALL:
      free(g_small_secret);
      g_have_small_secret = 0;
      break;
     case HUGE:
        // same as above
     case BIG:
        // same as above
  }
}
```

### exploitation: Exploit

The g_*_secret pointers are laid out so that if g_big_secret and g_huge_secret point to the same place, is possible to unlink a chunk whose fd and bk pointers point to &g_big_secret - 0x10 without failing forward and backward link checks (note: it is not strictly necessary for g_big_secret and g_huge_secret to be the same, since fd and bk can be adjusted so that &fd->bk == &bk->fd). to get into this situation, we want to get into the state where g_huge_secret points in front of an allocated g_sm

```c
#define unlink(AV, P, BK, FD) {                                            \
    FD = P->fd;                                                               \
    BK = P->bk;                                                               \
    if (__builtin_expect (FD->bk != P || BK->fd != P, 0))                     \
      malloc_printerr (check_action, "corrupted double-linked list", P, AV);  \
    else {                                                                    \
        FD->bk = BK;                                                          \
        BK->fd = FD;                                                          \
        if (!in_smallbin_range (P->size)                                      \
            && __builtin_expect (P->fd_nextsize != NULL, 0)) {                \
            ...                                                               \
          }                                                                   \
      }                                                                       \
}
```

**Fallback:** if g_big_secret and g_huge_secret point to the same place, is possible to unlink a chunk whose fd and bk pointers point to &g_big_secret - 0x10 without failing forward and backward link checks (note: it is not strictly necessary for g_big_secret and g_huge_secret to be the same, since fd and bk can

### exploitation: Exploit (command 2)

The g_*_secret pointers are laid out so that if g_big_secret and g_huge_secret point to the same place, is possible to unlink a chunk whose fd and bk pointers point to &g_big_secret - 0x10 without failing forward and backward link checks (note: it is not strictly necessary for g_big_secret and g_huge_secret to be the same, since fd and bk can be adjusted so that &fd->bk == &bk->fd). to get into this situation, we want to get into the state where g_huge_secret points in front of an allocated g_sm

Documented artifact:
+---------+------+
| big     |small |
+---------+------+-------+
| huge                   |
+--------------------+---+

**Fallback:** if g_big_secret and g_huge_secret point to the same place, is possible to unlink a chunk whose fd and bk pointers point to &g_big_secret - 0x10 without failing forward and backward link checks (note: it is not strictly necessary for g_big_secret and g_huge_secret to be the same, since fd and bk can

### exploitation: Exploit (command 3)

The g_*_secret pointers are laid out so that if g_big_secret and g_huge_secret point to the same place, is possible to unlink a chunk whose fd and bk pointers point to &g_big_secret - 0x10 without failing forward and backward link checks (note: it is not strictly necessary for g_big_secret and g_huge_secret to be the same, since fd and bk can be adjusted so that &fd->bk == &bk->fd). to get into this situation, we want to get into the state where g_huge_secret points in front of an allocated g_sm

Documented artifact:
+---------+------+
| big     |small |
+---------+------+--------------------+
| fake     fake_small fake_prev_inuse |
+--------------------+----------------+

**Fallback:** if g_big_secret and g_huge_secret point to the same place, is possible to unlink a chunk whose fd and bk pointers point to &g_big_secret - 0x10 without failing forward and backward link checks (note: it is not strictly necessary for g_big_secret and g_huge_secret to be the same, since fd and bk can

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2016/pwn100-secret-holder/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/pwn100-secret-holder/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
