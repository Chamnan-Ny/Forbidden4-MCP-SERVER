# ZFS 文件恢复

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6A658BFC807FBEDD`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/ZFS 文件恢复/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/ZFS%20文件恢复/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：Text File（200）+ Shell Script（250） 你拿到了一份 ZFS 的磁盘镜像，里面据说有某沉迷 ZFS 的出题人刚刚删除的 flag。 「ZFS，我懂的。」这样说着，你尝试挂载了这个镜像（请注意，以下命令仅供参考，且系统需要安装 ZFS 内核模块）： 但是里面却没有你想要的 flag，这是怎么回事呢？ 备注： 对于第一小题，你需要还原神秘消失的 flag1.txt。 对于第二小题，你需要还原神秘消失的 flag2.sh，并根据该 shell 脚本的内容恢复出更多信息，然后运行该脚本获得本小题的 flag。 打开/下载题目

## Concept

题目分类：general 题目分值：Text File（200）+ Shell Script（250） 你拿到了一份 ZFS 的磁盘镜像，里面据说有某沉迷 ZFS 的出题人刚刚删除的 flag。 「ZFS，我懂的。」这样说着，你尝试挂载了这个镜像（请注意，以下命令仅供参考，且系统需要安装 ZFS 内核模块）： 但是里面却没有你想要的 flag，这是怎么回事呢？ 备注： 对于第一小题，你需要还原神秘消失的 flag1.txt。 对于第二小题，你需要还原神秘消失的 flag2.sh，并根据该 shell 脚本的内容恢复出更多信息，然后运行该脚本获得本小题的 flag。 打开/下载题目

## Objective

Reproduce the documented solution for ZFS 文件恢复 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目描述
- 题解
- Text File
- Text File (command 2)

## Tools

file, binwalk, radare2

## Phases

### analysis: 题目描述

题目分类：general 题目分值：Text File（200）+ Shell Script（250） 你拿到了一份 ZFS 的磁盘镜像，里面据说有某沉迷 ZFS 的出题人刚刚删除的 flag。 「ZFS，我懂的。」这样说着，你尝试挂载了这个镜像（请注意，以下命令仅供参考，且系统需要安装 ZFS 内核模块）： 但是里面却没有你想要的 flag，这是怎么回事呢？ 备注： 对于第一小题，你需要还原神秘消失的 flag1.txt。 对于第二小题，你需要还原神秘消失的 flag2.sh，并根据该 shell 脚本的内容恢复出更多信息，然后运行该脚本获得本小题的 flag。 打开/下载题目

```bash
sudo losetup -fP ./zfs.img
sudo zpool import -d /dev/loop0 hg2024
cd /hg2024

# Hint: 使用以下命令取消挂载：
# sudo zpool export hg2024
# sudo losetup -d /dev/loop0
```

### analysis: 题解

题目灵感来源于 @taoky (sugoi!) 在调查 USTC 镜像站磁盘空间占用问题时提交的 bug：。当时我把这个有问题的 pool1/log dataset 打了个快照，send 到本地导入尝试排查，但是无论如何都无法复现，而且 ZFS 输出的大小也令人十分困惑： 与传统文件系统依靠 OS 做“已删除文件”的 accounting 不同，ZFS 会把“已删除但仍有 open fd”的文件移进一个叫做 delete queue 的“目录”中，这样即使系统发生崩溃，ZFS 本身仍然处于一致的状态，不像其他文件系统在开机后需要立刻 fsck，所以其实这中间差的容量都隐藏在 delete queue 里了。 解题显而易见地需要挂载镜像，这里推荐使用 Ubuntu 或者 Proxmox VE（什么您在用这么高端的系统？），它们自带了 zfs.ko 无需手动 DKMS 编译安装，能节省不少时间。 挂在之后首先发现的是一个空的 data 目录，可能有人已经预料到本题考察的就是硬核 ZFS 知识了（也可能有人直接猜到是谁出的题了）。根据题目名称 disk_snapshot，观察一下快照情况：

```bash
# zfs list -rt all hg2024
NAME                 USED  AVAIL  REFER  MOUNTPOINT
hg2024               130K  23.9M    13K  /hg2024
hg2024/data           23K  23.9M    12K  /hg2024/data
hg2024/data@mysnap    11K      -    16K  -
```

**Expected:** NAME                USED  AVAIL  REFER  MOUNTPOINT
pool1/log           173G  1.33T  2.73G  /mnt/mirrorlog
pool1/log@20240313  112K      -   170G  -

### analysis: Text File

本来我是想给一个 zfs send stream 文件作为题目附件的，但是那样就相当于直接告诉你 ZFS 有 send/receive 这个功能了，并且 zfs send 在不带参数的情况下默认是明文发送，那么你只需要把这个附件 receive 进一个地方，再重新 send 出来，就可以对新的 send stream 直接跑 grep 了，违背了本题的初衷。考虑到这一点，决定还是给 disk image 吧。这也是为什么恢复文件内容放在第一题，错误地估计了两题的难度。 如果你真的制造了一个 send stream 文件并且尝试打开它观察的话，你很快就会发现一大串小写字母，并且后面的内容大概是这样： 再大胆假设一下，前面的一串小写字母结尾是 fl，后面一串可读的文字开头是 ag{，那么它肯定就是 flag 了！ 以下是“正确”解法，全程高能 zdb 警告，并且还要 ddddd……因此这里强烈建议你在旁边打开一份 zdb(8) 以供随时查阅，下面将不再介绍 zdb 的参数。 首先你需要找到 ZFS delete queue，它可以从 ZFS master node（固定为 1 号 obje

```bash
# zdb -ddddd hg2024/data@mysnap 1
Dataset hg2024/data@mysnap [ZPL], ID 139, cr_txg 11, 16K, 8 objects, rootbp DVA[0]= [L0 DMU objset] fletcher4 lz4 unencrypted LE contiguous unique single size=1000L/200P birth=11L/11P fill=8 cksum=0000000d1b083d83:0000050fca7ea511:0001038dc0199371:0023d987a86dd034

    Object  lvl   iblk   dblk  dsize  dnsize  lsize   %full  type
         1    1   128K    512    512     512    512  100.00  ZFS master node
        dnode flags: USED_BYTES USERUSED_ACCOUNTED USEROBJUSED_ACCOUNTED
        dnode maxblkid: 0
        microzap: 512 bytes, 7 entries

                utf8only = 0
                VERSION = 5
                normalization = 0
                DELETE_QUEUE = 33
                SA_ATTRS = 32
                ROOT = 34
                casesensitivity = 0
Indirect blocks:
               0 L0 0:f000:200 200L/200P F=1 B=7/7 cksum=00000007070b98aa:00000222f74a5222:0000630246afb9e8:000d204779823196

                segment [0000000000000000, 0000000000000200) size   512
```

**Expected:** zvzifjqdusmrxesmhxlpwadknaqtmiyakrgqcgimngyzjltqoskuyojvicmrnyplplngtoythfcnmzjg
eeaharhrleqvkyppyhirmpynvqzlploluaixmprpghaqjfl^C^@^@^@^@^@^@^@^B^@^@^@^@^@^@^@^
^S^@^@^@^@^@^@^@^@^P^@^@^@^@^@^@^@^P^@^@^@^@^@^@^?^NTm.8^B^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@eo ^A^@^@Y!_^?^D
^@r2^]ؒeg'<REDACTED_FLAG>
...
# zdb -R hg2024 0:20e00:1000/a00:d
Found vdev: /dev/loop0

0:20e00:1000/a00:d
          0 1 2 3 4 5 6 7   8 9 a b c d e f  0123456789abcdef
000000:  7967786d6f656a74  6e686c63716a6468  tjeomxgyhdjqclhn
000010:  6f716466796c6f63  6866776675626d6a  colyfdqojmbufwfh
[...]
000fe0:  79706d7269687970  6f6c706c7a71766e  pyhirmpynvqzlplo
000ff0:  72706d786961756c  6c666a7161686770  luaixmprpghaqjfl

### analysis: Text File (command 2)

本来我是想给一个 zfs send stream 文件作为题目附件的，但是那样就相当于直接告诉你 ZFS 有 send/receive 这个功能了，并且 zfs send 在不带参数的情况下默认是明文发送，那么你只需要把这个附件 receive 进一个地方，再重新 send 出来，就可以对新的 send stream 直接跑 grep 了，违背了本题的初衷。考虑到这一点，决定还是给 disk image 吧。这也是为什么恢复文件内容放在第一题，错误地估计了两题的难度。 如果你真的制造了一个 send stream 文件并且尝试打开它观察的话，你很快就会发现一大串小写字母，并且后面的内容大概是这样： 再大胆假设一下，前面的一串小写字母结尾是 fl，后面一串可读的文字开头是 ag{，那么它肯定就是 flag 了！ 以下是“正确”解法，全程高能 zdb 警告，并且还要 ddddd……因此这里强烈建议你在旁边打开一份 zdb(8) 以供随时查阅，下面将不再介绍 zdb 的参数。 首先你需要找到 ZFS delete queue，它可以从 ZFS master node（固定为 1 号 obje

```bash
# zdb -ddddd hg2024/data@mysnap 33
Dataset hg2024/data@mysnap [ZPL], ID 139, cr_txg 11, 16K, 8 objects, rootbp DVA[0]= [L0 DMU objset] fletcher4 lz4 unencrypted LE contiguous unique single size=1000L/200P birth=11L/11P fill=8 cksum=0000000d1b083d83:0000050fca7ea511:0001038dc0199371:0023d987a86dd034

    Object  lvl   iblk   dblk  dsize  dnsize  lsize   %full  type
        33    1   128K    512      0     512    512  100.00  ZFS delete queue
        dnode flags: USED_BYTES USERUSED_ACCOUNTED USEROBJUSED_ACCOUNTED
        dnode maxblkid: 0
        microzap: 512 bytes, 2 entries

                2 = 2
                3 = 3
Indirect blocks:
               0 L0 EMBEDDED et=0 200L/34P B=11

                segment [0000000000000000, 0000000000000200) size   512
```

**Expected:** zvzifjqdusmrxesmhxlpwadknaqtmiyakrgqcgimngyzjltqoskuyojvicmrnyplplngtoythfcnmzjg
eeaharhrleqvkyppyhirmpynvqzlploluaixmprpghaqjfl^C^@^@^@^@^@^@^@^B^@^@^@^@^@^@^@^
^S^@^@^@^@^@^@^@^@^P^@^@^@^@^@^@^@^P^@^@^@^@^@^@^?^NTm.8^B^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@eo ^A^@^@Y!_^?^D
^@r2^]ؒeg'<REDACTED_FLAG>
...
# zdb -R hg2024 0:20e00:1000/a00:d
Found vdev: /dev/loop0

0:20e00:1000/a00:d
          0 1 2 3 4 5 6 7   8 9 a b c d e f  0123456789abcdef
000000:  7967786d6f656a74  6e686c63716a6468  tjeomxgyhdjqclhn
000010:  6f716466796c6f63  6866776675626d6a  colyfdqojmbufwfh
[...]
000fe0:  79706d7269687970  6f6c706c7a71766e  pyhirmpynvqzlplo
000ff0:  72706d786961756c  6c666a7161686770  luaixmprpghaqjfl

### analysis: Text File (command 3)

本来我是想给一个 zfs send stream 文件作为题目附件的，但是那样就相当于直接告诉你 ZFS 有 send/receive 这个功能了，并且 zfs send 在不带参数的情况下默认是明文发送，那么你只需要把这个附件 receive 进一个地方，再重新 send 出来，就可以对新的 send stream 直接跑 grep 了，违背了本题的初衷。考虑到这一点，决定还是给 disk image 吧。这也是为什么恢复文件内容放在第一题，错误地估计了两题的难度。 如果你真的制造了一个 send stream 文件并且尝试打开它观察的话，你很快就会发现一大串小写字母，并且后面的内容大概是这样： 再大胆假设一下，前面的一串小写字母结尾是 fl，后面一串可读的文字开头是 ag{，那么它肯定就是 flag 了！ 以下是“正确”解法，全程高能 zdb 警告，并且还要 ddddd……因此这里强烈建议你在旁边打开一份 zdb(8) 以供随时查阅，下面将不再介绍 zdb 的参数。 首先你需要找到 ZFS delete queue，它可以从 ZFS master node（固定为 1 号 obje

```bash
# zdb -ddddd hg2024/data@mysnap 2
Dataset hg2024/data@mysnap [ZPL], ID 139, cr_txg 11, 16K, 8 objects, rootbp DVA[0]= [L0 DMU objset] fletcher4 lz4 unencrypted LE contiguous unique single size=1000L/200P birth=11L/11P fill=8 cksum=0000000d1b083d83:0000050fca7ea511:0001038dc0199371:0023d987a86dd034

    Object  lvl   iblk   dblk  dsize  dnsize  lsize   %full  type
         2    2   128K     4K  3.50K     512     8K  100.00  ZFS plain file
                                               176   bonus  System attributes
        dnode flags: USED_BYTES USERUSED_ACCOUNTED USEROBJUSED_ACCOUNTED
        dnode maxblkid: 1
        path    on delete queue
        uid     0
        gid     0
        atime   Thu Mar  9 23:56:50 2006
        mtime   Sun May 29 03:49:29 1977
        ctime   Wed Oct 23 21:37:22 2024
        crtime  Wed Oct 23 21:37:22 2024
        gen     10
        mode    100644
        size    4135
        parent  34
        links   0
        pflags  840800000004
Indirect blocks:
               0 L1  0:21800:400 20000L/400P F=2 B=11/11 cksum=00000090a02a87e8:00005c1242163a70:001f9a22c2a8565e:07b4c5ba8259446b
               0  L0 0:20e00:a00 1000L/a00P F=1 B=11/11 cksum=0000014a1deb79ea:0001a7601903257e:0162d0f05c3cdc80:ddef6cee5f27f0da
            1000  L0 EMBEDDED et=0 1000L/49P B=11

                segment [0000000000000000, 0000000000002000) size    8K
```

**Expected:** zvzifjqdusmrxesmhxlpwadknaqtmiyakrgqcgimngyzjltqoskuyojvicmrnyplplngtoythfcnmzjg
eeaharhrleqvkyppyhirmpynvqzlploluaixmprpghaqjfl^C^@^@^@^@^@^@^@^B^@^@^@^@^@^@^@^
^S^@^@^@^@^@^@^@^@^P^@^@^@^@^@^@^@^P^@^@^@^@^@^@^?^NTm.8^B^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@
^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@^@eo ^A^@^@Y!_^?^D
^@r2^]ؒeg'<REDACTED_FLAG>
...
# zdb -R hg2024 0:20e00:1000/a00:d
Found vdev: /dev/loop0

0:20e00:1000/a00:d
          0 1 2 3 4 5 6 7   8 9 a b c d e f  0123456789abcdef
000000:  7967786d6f656a74  6e686c63716a6468  tjeomxgyhdjqclhn
000010:  6f716466796c6f63  6866776675626d6a  colyfdqojmbufwfh
[...]
000fe0:  79706d7269687970  6f6c706c7a71766e  pyhirmpynvqzlplo
000ff0:  72706d786961756c  6c666a7161686770  luaixmprpghaqjfl

### exploitation: Shell Script

如果你已经做出第一题了，那么恢复 shell 脚本文件肯定难不倒你了： 恢复出的脚本内容如下： 根据代码提示，需要拼出 flag_key 字符串，你只需要看一下 stat(1) 就知道还需要找出 flag1.txt 和本文件（$0）的 atime 和 mtime，相信这也难不倒已经被迫把 zdb 用熟练的你： 还原得到 flag_key 手工替换进脚本中： 运行脚本确认 sha256sum 结果正确即可得到 <REDACTED_FLAG>。

```bash
#!/bin/sh
flag_key="hg2024_$(stat -c %X.%Y flag1.txt)_$(stat -c %X.%Y "$0")_zfs"
echo "46c518b175651d440771836987a4e7404f84b20a43cc18993ffba7a37106f508  -" > /tmp/sha256sum.txt
printf "%s" "$flag_key" | sha256sum --check /tmp/sha256sum.txt || exit 1
printf "<REDACTED_FLAG>\n" "$(printf "%s" "$flag_key" | sha1sum | head -c 32)"
```

**Expected:** # zdb -R hg2024 0:20800:200
Found vdev: /dev/loop0

0:20800:200
          0 1 2 3 4 5 6 7   8 9 a b c d e f  0123456789abcdef
000000:  732f6e69622f2123  6b5f67616c660a68  #!/bin/sh.flag_k
000010:  30326768223d7965  61747328245f3432  ey="hg2024_$(sta
000020:  2e582520632d2074  3167616c66205925  t -c %X.%Y flag1
000030:  28245f297478742e  20632d2074617473  .txt)_$(stat -c
000040:  24222059252e5825  2273667a5f292230  %X.%Y "$0")_zfs"
000050:  3422206f6863650a  3731623831356336  .echo "46c518b17
000060:  3034346431353635  3839363338313737  5651d44077183698
000070:  3430343765346137  3461303262343866  7a4e7404f84b20a4
000080:  3339393831636333  3733613761626666  3cc18993ffba7a37
000090:  2038303566363031  742f203e20222d20  106f508  -" > /t
0000a0:  35326168732f706d  7478742e6d757336  mp/sha256sum.txt
0000b0:  2066746e6972700a  6624222022732522  .printf "%s" "$f
0000c0:  2279656b5f67616c  3532616873207c20  lag_key" | sha25
0000d0:  632d2d206d757336  6d742f206b636568  6sum --check /tm
0000e0:
...
# zdb -ddddd hg2024/data@mysnap 2
[...]
        atime   Thu Mar  9 23:56:50 2006
        mtime   Sun May 29 03:49:29 1977
[...]
# zdb -ddddd hg2024/data@mysnap 3
[...]
        atime   Mon Nov 10

### exploitation: Shell Script (command 2)

如果你已经做出第一题了，那么恢复 shell 脚本文件肯定难不倒你了： 恢复出的脚本内容如下： 根据代码提示，需要拼出 flag_key 字符串，你只需要看一下 stat(1) 就知道还需要找出 flag1.txt 和本文件（$0）的 atime 和 mtime，相信这也难不倒已经被迫把 zdb 用熟练的你： 还原得到 flag_key 手工替换进脚本中： 运行脚本确认 sha256sum 结果正确即可得到 <REDACTED_FLAG>。

```bash
#!/bin/sh
flag_key="hg2024_1141919810.233696969_2109876543.1357924680_zfs"
echo "46c518b175651d440771836987a4e7404f84b20a43cc18993ffba7a37106f508  -" > /tmp/sha256sum.txt
printf "%s" "$flag_key" | sha256sum --check /tmp/sha256sum.txt || exit 1
printf "<REDACTED_FLAG>\n" "$(printf "%s" "$flag_key" | sha1sum | head -c 32)"
```

**Expected:** # zdb -R hg2024 0:20800:200
Found vdev: /dev/loop0

0:20800:200
          0 1 2 3 4 5 6 7   8 9 a b c d e f  0123456789abcdef
000000:  732f6e69622f2123  6b5f67616c660a68  #!/bin/sh.flag_k
000010:  30326768223d7965  61747328245f3432  ey="hg2024_$(sta
000020:  2e582520632d2074  3167616c66205925  t -c %X.%Y flag1
000030:  28245f297478742e  20632d2074617473  .txt)_$(stat -c
000040:  24222059252e5825  2273667a5f292230  %X.%Y "$0")_zfs"
000050:  3422206f6863650a  3731623831356336  .echo "46c518b17
000060:  3034346431353635  3839363338313737  5651d44077183698
000070:  3430343765346137  3461303262343866  7a4e7404f84b20a4
000080:  3339393831636333  3733613761626666  3cc18993ffba7a37
000090:  2038303566363031  742f203e20222d20  106f508  -" > /t
0000a0:  35326168732f706d  7478742e6d757336  mp/sha256sum.txt
0000b0:  2066746e6972700a  6624222022732522  .printf "%s" "$f
0000c0:  2279656b5f67616c  3532616873207c20  lag_key" | sha25
0000d0:  632d2d206d757336  6d742f206b636568  6sum --check /tm
0000e0:
...
# zdb -ddddd hg2024/data@mysnap 2
[...]
        atime   Thu Mar  9 23:56:50 2006
        mtime   Sun May 29 03:49:29 1977
[...]
# zdb -ddddd hg2024/data@mysnap 3
[...]
        atime   Mon Nov 10

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/ZFS 文件恢复/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/ZFS%20文件恢复/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
