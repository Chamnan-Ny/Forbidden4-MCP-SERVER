# 加密的 U 盘

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E8E0280299285E7`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/加密的 U 盘/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/加密的%20U%20盘/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：200 题目链接：src/lukspwd.zip 这是一个关于 LUKS (Linux Unified Key Setup) 的故事。 第一天 小 T：「你要的随机过程的课件我帮你拷好了，在这个 U 盘里，LUKS 加密的密码是 suijiguocheng123123。」 小 Z：「啊，你又搞了 Linux 文件系统加密，真拿你没办法。我现在不方便用 Linux，我直接把这块盘做成磁盘镜像文件再回去处理吧。」 第二天 小 Z：「谢谢你昨天帮我拷的课件。你每次都搞这个加密，它真的安全吗？」 小 T：「当然了！你看，你还给我之后，我已经把这块盘的弱密码改掉了，现在是随机生成的强密码，这样除了我自己，世界上任何人都无法解密它了。」 小 Z：「我可不信。」 小 T：「你不信？你看，我现在往 U 盘里放一个 flag 文件，然后这个 U 盘就给你了，你绝对解密不出来这个文件的内容。当初搞 LUKS 的时候我可研究了好几天，班上可没人比我更懂加密！」

## Concept

题目分类：general 题目分值：200 题目链接：src/lukspwd.zip 这是一个关于 LUKS (Linux Unified Key Setup) 的故事。 第一天 小 T：「你要的随机过程的课件我帮你拷好了，在这个 U 盘里，LUKS 加密的密码是 suijiguocheng123123。」 小 Z：「啊，你又搞了 Linux 文件系统加密，真拿你没办法。我现在不方便用 Linux，我直接把这块盘做成磁盘镜像文件再回去处理吧。」 第二天 小 Z：「谢谢你昨天帮我拷的课件。你每次都搞这个加密，它真的安全吗？」 小 T：「当然了！你看，你还给我之后，我已经把这块盘的弱密码改掉了，现在是随机生成的强密码，这样除了我自己，世界上任何人都无法解密它了。」 小 Z：「我可不信。」 小 T：「你不信？你看，我现在往 U 盘里放一个 flag 文件，然后这个 U 盘就给你了，你绝对解密不出来这个文件的内容。当初搞 LUKS 的时候我可研究了好几天，班上可没人比我更懂加密！」

## Objective

Reproduce the documented solution for 加密的 U 盘 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 基础概念
- 基础概念 (command 2)
- 题解
- 题解 (command 2)

## Tools

file

## Phases

### analysis: 基础概念

在分析 day2.img 之前，要知道 LUKS 是啥，以及怎么挂载 day1.img 拿到随机过程的课件（实际上是小抄）。 打比方的话 LUKS 大概和 Windows 的 BitLocker 和 macOS 的 FileVault 差不多：加密硬盘/分区，就算坏人物理接触了你的设备，没有密码的情况下也无法获得硬盘里的内容。 LUKS 的操作通过 cryptsetup 程序进行。先 tldr 大概看看： 然后可以使用 losetup 将 day1.img 设置为回环设备——不过在此之前先看看里面有啥吧。 可以看到这是个 GPT 分区表的盘，里面有一个分区。然后就把磁盘文件 losetup 映射到 /dev/loop0 上。 P 参数会要求内核扫描新回环设备的分区表。没加也没事，sudo partprobe /dev/loop0 就行。然后就可以用 cryptsetup 打开 LUKS 分区了（起名 day1）： 和 Linux 其他地方输入密码的传统一致，没有回显，直接输入 suijiguocheng123123 即可。解密后的分区在 /dev/mapper/day1，然后挂载就行。

```bash
tldr -p linux cryptsetup

cryptsetup

Manage plain dm-crypt and LUKS (Linux Unified Key Setup) encrypted volumes.
More information: .

- Initialize a LUKS volume (overwrites all data on the partition):
    cryptsetup luksFormat /dev/sda1
 Open a LUKS volume and create a decrypted mapping at `/dev/mapper/target:

    cryptsetup luksOpen /dev/sda1 target

- Remove an existing mapping:
    cryptsetup luksClose target

- Change the LUKS volume's passphrase:
    cryptsetup luksChangeKey /dev/sda1
```

**Expected:** $ sudo losetup -P /dev/loop0 ./day1.img
...
$ sudo cryptsetup luksOpen /dev/loop0p1 day1
Enter passphrase for /dev/loop0p1:
$
...
$ mkdir day1_mp
$ sudo mount /dev/mapper/day1 ./day1_mp
$ cd day1_mp
$ ls -lh
total 31K
drwx------ 2 root root 12K Oct 18 23:52 lost+found
-rw-r--r-- 1 root root 19K Oct 18 23:52 随机过程.txt
$ head 随机过程.txt
常见随机变量分布和矩母函数
离散概率分布    P(X=x)  矩母函数 g(t)   EX      Var(X)
二项分布 B(n,p), 00    e^(-λ) λ^x/x!, x=1,2,…  e^(λ(e^t-1))    λ       λ
几何分布, 00     λe^(-λx), x>=0  λ/(λ-t) 1/λ     1/λ^2
Γ(n,λ) 分布 λ>0 λe^(-λx) (λx)^(n-1)/(n-1)!, x>=0        (λ/(λ-t))^n     n/λ     n/λ^2

### analysis: 基础概念 (command 2)

在分析 day2.img 之前，要知道 LUKS 是啥，以及怎么挂载 day1.img 拿到随机过程的课件（实际上是小抄）。 打比方的话 LUKS 大概和 Windows 的 BitLocker 和 macOS 的 FileVault 差不多：加密硬盘/分区，就算坏人物理接触了你的设备，没有密码的情况下也无法获得硬盘里的内容。 LUKS 的操作通过 cryptsetup 程序进行。先 tldr 大概看看： 然后可以使用 losetup 将 day1.img 设置为回环设备——不过在此之前先看看里面有啥吧。 可以看到这是个 GPT 分区表的盘，里面有一个分区。然后就把磁盘文件 losetup 映射到 /dev/loop0 上。 P 参数会要求内核扫描新回环设备的分区表。没加也没事，sudo partprobe /dev/loop0 就行。然后就可以用 cryptsetup 打开 LUKS 分区了（起名 day1）： 和 Linux 其他地方输入密码的传统一致，没有回显，直接输入 suijiguocheng123123 即可。解密后的分区在 /dev/mapper/day1，然后挂载就行。

```bash
fdisk -l ./day1.img
Disk ./day1.img: 20 MiB, 20971520 bytes, 40960 sectors
Units: sectors of 1 * 512 = 512 bytes
Sector size (logical/physical): 512 bytes / 512 bytes
I/O size (minimum/optimal): 512 bytes / 512 bytes
Disklabel type: gpt
Disk identifier: E1D1730D-1029-44A4-898B-FEBC77E7884F

Device      Start   End Sectors Size Type
./day1.img1  2048 40926   38879  19M Linux filesystem
```

**Expected:** $ sudo losetup -P /dev/loop0 ./day1.img
...
$ sudo cryptsetup luksOpen /dev/loop0p1 day1
Enter passphrase for /dev/loop0p1:
$
...
$ mkdir day1_mp
$ sudo mount /dev/mapper/day1 ./day1_mp
$ cd day1_mp
$ ls -lh
total 31K
drwx------ 2 root root 12K Oct 18 23:52 lost+found
-rw-r--r-- 1 root root 19K Oct 18 23:52 随机过程.txt
$ head 随机过程.txt
常见随机变量分布和矩母函数
离散概率分布    P(X=x)  矩母函数 g(t)   EX      Var(X)
二项分布 B(n,p), 00    e^(-λ) λ^x/x!, x=1,2,…  e^(λ(e^t-1))    λ       λ
几何分布, 00     λe^(-λx), x>=0  λ/(λ-t) 1/λ     1/λ^2
Γ(n,λ) 分布 λ>0 λe^(-λx) (λx)^(n-1)/(n-1)!, x>=0        (λ/(λ-t))^n     n/λ     n/λ^2

### analysis: 题解

读 man cryptsetup，发现可以 dump master key: 然后把 master key (MK dump) 存成二进制文件。 再次阅读 man cryptsetup，可以看到 luksOpen 有个 --master-key-file 的参数。 可以看到解密成功了。之后做什么大家都会了吧（ 别忘了做完之后 umount, cryptsetup luksClose 与 losetup -D 清理现场。

```bash
sudo cryptsetup luksDump --dump-master-key /dev/loop0p1

WARNING!
========
The header dump with volume key is sensitive information
that allows access to encrypted partition without a passphrase.
This dump should be stored encrypted in a safe place.

Are you sure? (Type 'yes' in capital letters): YES
Enter passphrase for /dev/loop0p1:
LUKS header information for /dev/loop0p1
Cipher name:    aes
Cipher mode:    xts-plain64
Payload offset: 32768
UUID:           e9a660d5-4a91-4dca-bda5-3f6a49eea998
MK bits:        512
MK dump:        be 97 db 91 5c 30 47 ce 1c 59 c5 c0 8c 75 3c 40
                72 35 85 9d fe 49 c0 52 c4 f5 26 60 af 3e d4 2c
                ec a3 60 53 aa 96 70 4d f3 f2 ff 56 8f 49 a1 82
                60 18 7c 58 d7 6a ec e8 00 c1 90 c1 88 43 f8 9a
```

**Expected:** $ sudo losetup -P /dev/loop1 ./day2.img
$ sudo cryptsetup luksOpen /dev/loop1p1 day2 --master-key-file masterkey.bin

### analysis: 题解 (command 2)

读 man cryptsetup，发现可以 dump master key: 然后把 master key (MK dump) 存成二进制文件。 再次阅读 man cryptsetup，可以看到 luksOpen 有个 --master-key-file 的参数。 可以看到解密成功了。之后做什么大家都会了吧（ 别忘了做完之后 umount, cryptsetup luksClose 与 losetup -D 清理现场。

```bash
echo 'be 97 db 91 5c 30 47 ce 1c 59 c5 c0 8c 75 3c 40 72 35 85 9d fe 49 c0 52 c4 f5 26 60 af 3e d4 2c ec a3 60 53 aa 96 70 4d f3 f2 ff 56 8f 49 a1 82 60 18 7c 58 d7 6a ec e8 00 c1 90 c1 88 43 f8 9a' | tr -d ' ' | xxd -r -p > masterkey.bin
hexdump -C masterkey.bin
00000000  be 97 db 91 5c 30 47 ce  1c 59 c5 c0 8c 75 3c 40  |....\0G..Y...u.,|
00000020  ec a3 60 53 aa 96 70 4d  f3 f2 ff 56 8f 49 a1 82  |..`S..pM...V.I..|
00000030  60 18 7c 58 d7 6a ec e8  00 c1 90 c1 88 43 f8 9a  |`.|X.j.......C..|
00000040
```

**Expected:** $ sudo losetup -P /dev/loop1 ./day2.img
$ sudo cryptsetup luksOpen /dev/loop1p1 day2 --master-key-file masterkey.bin

### analysis: 题解 (command 3)

读 man cryptsetup，发现可以 dump master key: 然后把 master key (MK dump) 存成二进制文件。 再次阅读 man cryptsetup，可以看到 luksOpen 有个 --master-key-file 的参数。 可以看到解密成功了。之后做什么大家都会了吧（ 别忘了做完之后 umount, cryptsetup luksClose 与 losetup -D 清理现场。

```bash
mkdir day2_mp
sudo mount /dev/mapper/day2 day2_mp/
cat day2_mp/flag.txt
<REDACTED_FLAG>
```

**Expected:** $ sudo losetup -P /dev/loop1 ./day2.img
$ sudo cryptsetup luksOpen /dev/loop1p1 day2 --master-key-file masterkey.bin

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/加密的 U 盘/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/加密的%20U%20盘/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
