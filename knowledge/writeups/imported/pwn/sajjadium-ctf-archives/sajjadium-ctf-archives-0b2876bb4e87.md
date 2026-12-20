# fuse

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F43A65D66AD8FAD`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/N1CTF/2022/pwn/fuse/src/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/N1CTF/2022/pwn/fuse/src/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

this is for my OS lecture file system lab I intend to implement a XV6-like file system on fuse that can work in a real Linux machine 到目前为止已经基本完成，此项目只是玩具（还挺好玩的），并且存在许多 bug，我会尽量慢慢修复，虽然只是可能。虽然有单元测试，但是覆盖面并不全（写测试还是有点困难，特别是如果想要 cover 所有的 cases） 当然有许多许多细节还没有做好，比如权限控制，目前并没有鉴权，chmod 的存在只是为了让文件可执行；比如调用的返回值（errno）并没有按照文档一个个配好。由于这里比较繁琐，并且超出了我玩一玩的需求，所以可能不准备搞了

## Concept

this is for my OS lecture file system lab I intend to implement a XV6-like file system on fuse that can work in a real Linux machine 到目前为止已经基本完成，此项目只是玩具（还挺好玩的），并且存在许多 bug，我会尽量慢慢修复，虽然只是可能。虽然有单元测试，但是覆盖面并不全（写测试还是有点困难，特别是如果想要 cover 所有的 cases） 当然有许多许多细节还没有做好，比如权限控制，目前并没有鉴权，chmod 的存在只是为了让文件可执行；比如调用的返回值（errno）并没有按照文档一个个配好。由于这里比较繁琐，并且超出了我玩一玩的需求，所以可能不准备搞了

## Objective

Reproduce the documented solution for fuse and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
mkdir build && cd ./build
cmake .. -DCMAKE_BUILD_TYPE=Release
make

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
./build/mkfs/mkfs.myfuse
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
./build/myfuse /path/to/mount --device_path
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/N1CTF/2022/pwn/fuse/src/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/N1CTF/2022/pwn/fuse/src/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
