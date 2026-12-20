# The Rise of Sky

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3948704A8CADA94D`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/realworld-ctf-2022/riseofsky/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/realworld-ctf-2022/riseofsky/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** 2022
**Difficulty:** 

## Description

Lo and behold, here be live streaming on the SKY810. nc {target_ip} 9999 attachment An CramFS Filesystem image is given. The filesystem image can be mounted in Linux, and the mounted filesystem had a RTSP daemon inside it. /usr/bin/server is an ELF file with C-SKY 810 CPU. There is an official toolchain for compiler and disassembler; we built buildroot, qemu and binutils-gdb from c-sky for testing and disassembling the binary. However, IDA Pro, Binary Ninja and Ghidra does not support it. While radare2 seemed to support C-SKY as a variant of MCore CPU, the disassembler didn't work well in this case. (endian issue?) So we relied on the output of objdump command. We also ran strings against the daemon, it seemed like Micro-RTSP project has the exact same string as the binary has.

## Concept

There is a buffer-overflow vulnerability in Micro-RTSP (10000 - 1024) which the destination buffer is in .bss section: [1] copies the request from the socket, and [2] copies client_port part. Since aRequestSize and the size of CurRequest have the maximum size of RTSP_BUFFER_SIZE bytes (10000) and CP is 1024 bytes, we can overwrite up to 8976 bytes on the .bss section since CP is defined as a static variable. However, after reproducing the vulnerability against the given binary, we found that it actually triggers a stack buffer overflow, modifying the PC register. After analysis, it seemed like instead of stack -> .bss flow, it had .bss -> stack flow of strcpy. Since the binary does not have

## Objective

Reproduce the documented solution for The Rise of Sky and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Vulnerability

## Tools

netcat, gdb, checksec, objdump, strings, file, ghidra, ida, radare2

## Phases

### analysis: Vulnerability

There is a buffer-overflow vulnerability in Micro-RTSP (10000 - 1024) which the destination buffer is in .bss section: [1] copies the request from the socket, and [2] copies client_port part. Since aRequestSize and the size of CurRequest have the maximum size of RTSP_BUFFER_SIZE bytes (10000) and CP is 1024 bytes, we can overwrite up to 8976 bytes on the .bss section since CP is defined as a static variable. However, after reproducing the vulnerability against the given binary, we found that it

Documented artifact:
bool CRtspSession::ParseRtspRequest(char const * aRequest, unsigned aRequestSize)
{
    char CmdName[RTSP_PARAM_STRING_MAX];
    static char CurRequest[RTSP_BUFFER_SIZE]; // Note: we assume single threaded, this large buf we keep off of the tiny stack
    unsigned CurRequestSize;

    Init();
    CurRequestSize = aRequestSize;
    memcpy(CurRequest,aRequest,aRequestSize); // [1]
...
    static char CP[1024];
...
    ClientPortPtr = strstr(CurRequest,"client_port");
    if (ClientPortPtr != nullptr)
    {
        TmpPtr = strstr(ClientPortPtr,"\r\n");
        if (TmpPtr != nullptr)
        {
            TmpPtr[0] = 0x00;
            strcpy(CP,ClientPortPtr); // [2]

**Expected:** return address to point our request buffer, which contains the shellcode.

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/realworld-ctf-2022/riseofsky/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/realworld-ctf-2022/riseofsky/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
