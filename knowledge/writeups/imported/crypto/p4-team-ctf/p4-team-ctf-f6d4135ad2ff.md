# crypto, 300p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F2F5390FE772D0A`
> Repository: p4-team/ctf
> Original path: 2017-05-18-confidence-finals/crypto/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-05-18-confidence-finals/crypto/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2017 05 18 Confidence Finals
**Difficulty:** 

## Description

The only serious 100% crypto challenge on CONFidence - thanks to adami (creator). I heard that it was originally supposed to be harder, but during internal testing it turned out that there was obvious unintended solution and it was left that way. We are given file with "crypto service" code (see attached enc_service.c ). There are 16 "slots" for encryption keys in binary, and we have four operations: copy key from Ith slot to "current_key" slot (if Ith key is shorter than current_key, not all will be overwritten). change Ith key to N random bytes change data encrypt data with 16 bytes of current_key. My solution was not perfect, because it turned out that there was easier way, but i'll descr

## Concept

The only serious 100% crypto challenge on CONFidence - thanks to adami (creator). I heard that it was originally supposed to be harder, but during internal testing it turned out that there was obvious unintended solution and it was left that way. We are given file with "crypto service" code (see attached enc_service.c ). There are 16 "slots" for encryption keys in binary, and we have four operations: copy key from Ith slot to "current_key" slot (if Ith key is shorter than current_key, not all will be overwritten). change Ith key to N random bytes change data encrypt data with 16 bytes of current_key. My solution was not perfect, because it turned out that there was easier way, but i'll descr

## Objective

Reproduce the documented solution for crypto, 300p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- ENG (command 2)
- ENG (command 3)

## Tools

python, file, pycryptodome

## Phases

### analysis: ENG

The only serious 100% crypto challenge on CONFidence - thanks to adami (creator). I heard that it was originally supposed to be harder, but during internal testing it turned out that there was obvious unintended solution and it was left that way. We are given file with "crypto service" code (see attached enc_service.c ). There are 16 "slots" for encryption keys in binary, and we have four operations: copy key from Ith slot to "current_key" slot (if Ith key is shorter than current_key, not all wi

```cpp
int i;
for (i = 0; i < NUM_KEYS; i++) {
        regenerate_key(i, MAX_KEY_LEN);
}

int fd = open("flag.txt", O_RDONLY);
read(fd, data, DATA_SIZE);
close(fd);

load_key(MASTER_KEY_INDEX);
encrypt();

memset(data, 0, DATA_SIZE);
regenerate_key(MASTER_KEY_INDEX, MAX_KEY_LEN);
```

**Expected:** current key:    [K0, K1, K2, K3, K4, ...]
K0:             [K0, ?,  ?,  ?,  ?,  ...]

### analysis: ENG (command 2)

The only serious 100% crypto challenge on CONFidence - thanks to adami (creator). I heard that it was originally supposed to be harder, but during internal testing it turned out that there was obvious unintended solution and it was left that way. We are given file with "crypto service" code (see attached enc_service.c ). There are 16 "slots" for encryption keys in binary, and we have four operations: copy key from Ith slot to "current_key" slot (if Ith key is shorter than current_key, not all wi

```python
good = encrypt()
while True:
    regenerate(0, 1)
    load(0)
    next = encrypt()

    if next == good:
        break
```

**Expected:** current key:    [K0, K1, K2, K3, K4, ...]
K0:             [K0, ?,  ?,  ?,  ?,  ...]

### analysis: ENG (command 3)

The only serious 100% crypto challenge on CONFidence - thanks to adami (creator). I heard that it was originally supposed to be harder, but during internal testing it turned out that there was obvious unintended solution and it was left that way. We are given file with "crypto service" code (see attached enc_service.c ). There are 16 "slots" for encryption keys in binary, and we have four operations: copy key from Ith slot to "current_key" slot (if Ith key is shorter than current_key, not all wi

Documented artifact:
current key:    [K0, K1, K2, K3, K4, ...]
K0:             [K0, ?,  ?,  ?,  ?,  ...]
K1:             [?,  K1, ?,  ?,  ?,  ...]
K2:             [?,  ? , K2, ?,  ?,  ...]
...

**Expected:** current key:    [K0, K1, K2, K3, K4, ...]
K0:             [K0, ?,  ?,  ?,  ?,  ...]

## Source

- Repository: `p4-team/ctf`
- Path: `2017-05-18-confidence-finals/crypto/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-05-18-confidence-finals/crypto/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
