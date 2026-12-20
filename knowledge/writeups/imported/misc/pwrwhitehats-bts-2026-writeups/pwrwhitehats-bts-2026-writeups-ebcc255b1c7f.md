# minfs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F7E74068175C37FB`
> Repository: PWrWhiteHats/BtS-2026-Writeups
> Original path: misc/minfs/solution/README.md
> Source: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/misc/minfs/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Let's connect to the challenge Nothing happened, but we weren't disconnected, perhaps it's a shell without stderr We are now certain it is bash, but we're missing common binaries. We have to extract these .png files in order to proceed further.

## Concept

Let's connect to the challenge Nothing happened, but we weren't disconnected, perhaps it's a shell without stderr We are now certain it is bash, but we're missing common binaries. We have to extract these .png files in order to proceed further.

## Objective

Reproduce the documented solution for minfs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup for `misc/minfs
- Writeup for `misc/minfs` (command 2)
- Writeup for `misc/minfs` (command 3)
- Extracting Flag Shards

## Tools

netcat

## Phases

### analysis: Writeup for `misc/minfs`

Let's connect to the challenge Nothing happened, but we weren't disconnected, perhaps it's a shell without stderr We are now certain it is bash, but we're missing common binaries. We have to extract these .png files in order to proceed further.

```bash
nc localhost 1337
ls
```

### analysis: Writeup for `misc/minfs` (command 2)

Let's connect to the challenge Nothing happened, but we weren't disconnected, perhaps it's a shell without stderr We are now certain it is bash, but we're missing common binaries. We have to extract these .png files in order to proceed further.

```bash
ls 2>&1
/bin/bash: line 2: ls: command not found
```

### analysis: Writeup for `misc/minfs` (command 3)

Let's connect to the challenge Nothing happened, but we weren't disconnected, perhaps it's a shell without stderr We are now certain it is bash, but we're missing common binaries. We have to extract these .png files in order to proceed further.

```bash
echo /*
/bin /dev /etc /flag /proc /sys
echo /flag/*
/flag/shard_1.png /flag/shard_10.png /flag/shard_11.png /flag/shard_12.png /flag/shard_2.png /flag/shard_3.png /flag/shard_4.png /flag/shard_5.png /flag/shard_6.png /flag/shard_7.png /flag/shard_8.png /flag/shard_9.png
```

### flag_recovery: Extracting Flag Shards

We can only use builtin shell commands. Typical echo fails as it misses null bytes \0 which are necessary in PNG format. Let's use printf We then have to merge these bytes back on our side. And then merge the shards to read the answer. It is a simple ASCII sequence which we have to decode:

```bash
echo 'echo $( shard_1.png
```

### flag_recovery: Extracting Flag Shards (command 2)

We can only use builtin shell commands. Typical echo fails as it misses null bytes \0 which are necessary in PNG format. Let's use printf We then have to merge these bytes back on our side. And then merge the shards to read the answer. It is a simple ASCII sequence which we have to decode:

```bash
nc localhost 1337 | tee shard_1.out
LC_ALL=C
i=0
printf 'i   byte\n'
while IFS= read -rd '' -n1 byte; do
  printf '%-3d %-3d\n' "$((i++))" "'$byte"
done < /flag/shard_1.png
```

### flag_recovery: Extracting Flag Shards (command 3)

We can only use builtin shell commands. Typical echo fails as it misses null bytes \0 which are necessary in PNG format. Let's use printf We then have to merge these bytes back on our side. And then merge the shards to read the answer. It is a simple ASCII sequence which we have to decode:

```py
a = bytearray()
with open('res.out', 'r') as fin:
    data = fin.readlines()[1:]
    for b in data:
        b = b.strip()
        byte = b.split(" ")[-1]
        a.append(int(byte))
        
with open('flag.png', 'wb') as fout:
    fout.write(a)
```

## Source

- Repository: `PWrWhiteHats/BtS-2026-Writeups`
- Path: `misc/minfs/solution/README.md`
- Commit: `64019cc2850bad31610780ce87689b74d3dc3977`
- URL: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/misc/minfs/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
