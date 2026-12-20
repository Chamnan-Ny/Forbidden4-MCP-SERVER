# minfs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CCFED7F30102B5C`
> Repository: PWrWhiteHats/BtS-2026-Writeups
> Original path: misc/minfs/challenge/README.md
> Source: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/misc/minfs/challenge/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

We are targeting a flag stored on a host with no utilities. Can you manage to get it? Connection info nc localhost 1337

## Concept

We are targeting a flag stored on a host with no utilities. Can you manage to get it? Connection info nc localhost 1337

## Objective

Reproduce the documented solution for minfs and recover the flag.

## Prerequisites

- Both socat and bash must be statically compiles as the are no dynamic libraries, nor ldd in container fs. socat-static bash-static

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Dependencies
- Dependencies (command 2)
- Container

## Tools

wget, netcat, socat, openssl, git, docker

## Phases

### analysis: Dependencies

Both socat and bash must be statically compiles as the are no dynamic libraries, nor ldd in container fs. socat-static bash-static

```bash
git clone https://repo.or.cz/socat.git socat-src
cd socat-src
export CC=musl-gcc
export CFLAGS="-static -O2 -fstack-protector-all"
export LDFLAGS="-static -Wl,-z,relro,-z,now"
./configure --disable-openssl --disable-readline

make clean
make -j
cp socat ../socat
```

### analysis: Dependencies (command 2)

Both socat and bash must be statically compiles as the are no dynamic libraries, nor ldd in container fs. socat-static bash-static

```bash
wget https://ftp.gnu.org/gnu/bash/bash-5.3.tar.gz
tar -xzf bash-5.3.tar.gz
rm bash-5.3.tar.gz
cd bash-5.3
export CC=gcc
export CFLAGS="-static-pie -fstack-protector-all"
export LDFLAGS="-static-pie -Wl,-z,relro,-z,now"
./configure

make clean
make -j
cp bash ../bash
```

### analysis: Container

misc/minfs Create and run docker image using

```bash
./generator.py # if output/ not present
docker compose up -d --build
```

## Source

- Repository: `PWrWhiteHats/BtS-2026-Writeups`
- Path: `misc/minfs/challenge/README.md`
- Commit: `64019cc2850bad31610780ce87689b74d3dc3977`
- URL: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/misc/minfs/challenge/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
