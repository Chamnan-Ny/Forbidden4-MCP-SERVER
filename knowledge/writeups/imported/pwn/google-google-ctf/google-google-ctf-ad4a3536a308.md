# pwn webz

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3517A2B9FB8379E3`
> Repository: google/google-ctf
> Original path: 2025/quals/pwn-webz/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/pwn-webz/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** 2025
**Difficulty:** 

## Description

So you are pretty good at browser pwn. Let's try something new. Maybe The WebP 0day inspired you too?

## Concept

So you are pretty good at browser pwn. Let's try something new. Maybe The WebP 0day inspired you too?

## Objective

Reproduce the documented solution for pwn webz and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

git

## Phases

### exploitation: Exploitation

google-zlib removes the oversubscribed & incomplete tree checks from zlib (similar to the bug that led to the webp 0day from 2023). google-zlib also allocates a large enough buffer to account for oversubscribed & incomplete trees – 210 entries – so that oversubscribed & incomplete tree combinations cannot result in OOB writes in the huffman table itself, like the webp 0day from 2023 did. However, there are other methods for exploiting incorrect oversubscribed & incomplete tree checks. In zlib sp

Documented artifact:
From 2c282408771115b3cf80eeb9572927b796ddea79 Mon Sep 17 00:00:00 2001
From: Brendon Tiszka 
Date: Wed, 21 May 2025 15:11:52 +0000
Subject: [PATCH] [google-zlib] Increase Huffman Table Size

The basic idea is to use a bigger root & secondary table for both
dists and lens, allowing us to avoid oversubscription chekcs.
---
 inftrees.c | 18 ------------------
 inftrees.h | 18 +++++-------------
 2 files changed, 5 insertions(+), 31 deletions(-)

diff --git a/inftrees.c b/inftrees.c
index a127e6b..7a8dd2e 100644
--- a/inftrees.c
+++ b/inftrees.c
@@ -122,16 +122,6 @@ int ZLIB_INTERNAL inflate_table(codetype type, unsigned short FAR *lens,
         if (count[min] != 0) break;
     if (root  0 && (type == CODES || max != 1))
-        return -1;                      /* incomplete set */
-
     /* generate offsets into symbol table for each length for sorting */
     offs[1] = 0;
     for (len

## Source

- Repository: `google/google-ctf`
- Path: `2025/quals/pwn-webz/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/pwn-webz/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
