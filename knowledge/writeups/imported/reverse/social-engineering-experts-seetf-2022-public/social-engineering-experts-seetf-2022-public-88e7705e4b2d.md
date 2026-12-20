# snappy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5249D9F1C0C8DA10`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: reversing/susware/src/snappy/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/reversing/susware/src/snappy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

Snappy, a fast compressor/decompressor. https://github.com/google/snappy/actions/workflows/build.yml Introduction ============ Snappy is a compression/decompression library. It does not aim for maximum compression, or compatibility with any other compression library; instead, it aims for very high speeds and reasonable compression. For instance, compared to the fastest mode of zlib, Snappy is an order of magnitude faster for most inputs, but the resulting compressed files are anywhere from 20% to 100% bigger. (For more information, see "Performance", below.) Snappy has the following properties: Fast: Compression speeds at 250 MB/sec and beyond, with no assembler code. See "Performance" below. Stable: Over the last few years, Snappy has compressed and decompressed petabytes of data in Google's production environment. The Snappy bitstream format is stable and will not change between versio

## Concept

Snappy, a fast compressor/decompressor. https://github.com/google/snappy/actions/workflows/build.yml Introduction ============ Snappy is a compression/decompression library. It does not aim for maximum compression, or compatibility with any other compression library; instead, it aims for very high speeds and reasonable compression. For instance, compared to the fastest mode of zlib, Snappy is an order of magnitude faster for most inputs, but the resulting compressed files are anywhere from 20% to 100% bigger. (For more information, see "Performance", below.) Snappy has the following properties: Fast: Compression speeds at 250 MB/sec and beyond, with no assembler code. See "Performance" below. Stable: Over the last few years, Snappy has compressed and decompressed petabytes of data in Google's production environment. The Snappy bitstream format is stable and will not change between versio

## Objective

Reproduce the documented solution for snappy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
git submodule update --init
mkdir build
cd build && cmake ../ && make
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
snappy::Compress(input.data(), input.size(), &output);

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
snappy::Uncompress(input.data(), input.size(), &output);

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `reversing/susware/src/snappy/README.md`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/reversing/susware/src/snappy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
