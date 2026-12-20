# Linux新版内核下内存取证分析附CTF题

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DAAAFE188E3E8FC1`
> Repository: Dest1ny-Sec/Des-CTF-Knowledge
> Original path: CTF大赛WP集合/articles/Linux新版内核下内存取证分析附CTF题.full.md
> Source: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/CTF大赛WP集合/articles/Linux新版内核下内存取证分析附CTF题.full.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF大赛WP集合
**Difficulty:** 

## Description

[图片已移除] [图片已移除] [图片已移除] [图片已移除] [图片已移除] [图片已移除] [图片已移除] [图片已移除] [图片已移除] [图片已移除]

## Concept

[图片已移除] [图片已移除] [图片已移除] [图片已移除] [图片已移除] [图片已移除] [图片已移除] [图片已移除] [图片已移除] [图片已移除]

## Objective

Reproduce the documented solution for Linux新版内核下内存取证分析附CTF题 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

wget, python, volatility, git, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Linux version 5.15.0-43-generic (buildd@lcy02-amd64-076) (gcc (Ubuntu 11.2.0-19ubuntu1) 11.2.0, GNU ld (GNU Binutils for Ubuntu) 2.38) #46-Ubuntu SMP Tue Jul 12 10:30:17 UTC 2022 (Ubuntu 5.15.0-43.46-generic 5.15.39)
由于Volatility2的方案在Ubuntu22.04尚未人成功实现, 需要从vol源码角度和Linux内核方向进行修改.本文不再介绍该种思路.

但是对于指定的系统生成profile, 提供以下使用docker快速生成策略的解决方案. 可应用在其他场景. 如: 可用于出题对互联网尚未发布的策略文件, 使用“较新”系统进行出题.

具体原理, 参照官方说明:[https://github.com/volatilityfoundation/volatility/wiki/Linux](https://github.com/volatilityfoundation/volatility/wiki/Linux)

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
./dwarf2json linux --elf /usr/lib/debug/boot/vmlinux-4.4.0-137-generic > output.json
附: 若出现多次错误等问题,可以删除附加源,重新添加即可.
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
git clone 
cd dwarf2json/
go build
wget 
# 使用能适用该内核的操作系统 (ubuntu 18.04 / 20.04 / etc)
docker run -it --rm -v $PWD:<REDACTED_SECRET> ubuntu:18.04 /bin/bash
/# cd /volatility/
/volatility
# dpkg -i linux-image-unsigned-5.15.0-48-generic-dbgsym_5.15.0-48.54_amd64.ddeb
/volatility
# dpkg -i linux-image-unsigned-5.15.0-48-generic-dbgsym_5.15.0-48.54_amd64.ddeb
/volatility
# ./dwarf2json linux --elf /usr/lib/debug/boot/vmlinux-5.15.0-48-generic > linux-image-5.15.0-48-generic.json

cp linux-image-4.15.0-184-generic.json ./volatility3/volatility3/framework/symbols/linux
banners.Banners     Attempts to identify potential linux banners in an
    linux.bash.Bash     Recovers bash command history from memory.
    linux.check_afinfo.Check_afinfo
    linux.check_creds.Check_creds
    linux.check_idt.Check_idt
    linux.check_modules.Check_modules
    linux.check_syscall.Check_syscall
    linux.elfs.Elfs     Lists all memory mapped ELF files for all processes.
    linux.keyboard_notifiers.Keyboard_notifiers
    linux.kmsg.Kmsg     Kernel log buffer reader
    linux.lsmod.Lsmod   Lists loaded kernel modules.
    linux.lsof.Lsof     Lists all memory maps for all processes.
    linux.malfind.Malfind
    linux.mountinfo.MountInfo
    linux.proc.Maps     Lists all memory maps for all processes.
    linux.psaux.PsAux   Lists processes with their command line arguments
    linux.pslist.PsList
                        Lists the processes present in a particular linux
    linux.pstree.PsTree
    linux.tty_check.tty_check
python vol.py -f ~/Documents/ctf/sakei/dump.mem  linux.psaux.PsAux
import sys

try:
    password = <REDACTED_SECRET>
except:
    print("Usage: ./wallet password")
    exit()

words = []
with open("bip39list.txt", "r") as f:
    words = f.read().splitlines()

code = 0x26F4036773F33FD1BC4E55616472CD7F65086B670B2DD5B84BB4D16F02730E734F72E500
code = bin(code)[2:]
code = str(code.zfill((len(code)+(12-len(code)%12))))

mnemonic = []

for i in range(0, len(code), 12):
    mnemonic.append(words[int(code[i:(i+12)],2)-1])

print(" ".join(mnemonic))

# output:
evidence leopard solution layer legend danger orient project silver flower wrong path stove throw fortune report nuclear old target exact broom hawk toss paper
Linux version 4.19.0-21-amd64 (debian-kernel@lists.debian.org) (gcc version 8.3.0 (Debian 8.3.0-6)) #1 SMP Debian 4.19.249-2 (2022-06-30)
题目具体细节, 本文不详细叙述, 相关文件都是按照原始数据保存在文件中, 可以直接使用010 editor打开后搜索关键信息
```

## Source

- Repository: `Dest1ny-Sec/Des-CTF-Knowledge`
- Path: `CTF大赛WP集合/articles/Linux新版内核下内存取证分析附CTF题.full.md`
- Commit: `f10349b4800ec704f7b2514618bc20ea97da5119`
- URL: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/CTF大赛WP集合/articles/Linux新版内核下内存取证分析附CTF题.full.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
