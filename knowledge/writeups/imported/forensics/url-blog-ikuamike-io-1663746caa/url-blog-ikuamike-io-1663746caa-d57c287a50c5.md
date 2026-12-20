# SheHacksKE HackFest 2021 CTF WriteUp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FE7D0E298BA2A1B7`
> Repository: url/blog-ikuamike-io-1663746caa
> Original path: https://blog.ikuamike.io/posts/2021/hackfest-2021-ctf/
> Source: https://blog.ikuamike.io/posts/2021/hackfest-2021-ctf/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Hackfest 2021 Ctf.html
**Difficulty:** 

## Description

@SheHacksKE held their yearly hackfest event in October 2021 but it was online this year. The event included a CTF that was facilitated by @eKRAALhub . @mystic_kev and I participated in the CTF as NoPwnNoGain and won it by completed all challenges. This writeup is for the challenges I was able to solve.

## Concept

@SheHacksKE held their yearly hackfest event in October 2021 but it was online this year. The event included a CTF that was facilitated by @eKRAALhub . @mystic_kev and I participated in the CTF as NoPwnNoGain and won it by completed all challenges. This writeup is for the challenges I was able to solve.

## Objective

Reproduce the documented solution for SheHacksKE HackFest 2021 CTF WriteUp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Camera Kernel⌗
- 2. Backups⌗
- 2. Backups⌗ (command 2)
- 4. Leaky Developer⌗

## Tools

nmap, file, binwalk, openssl

## Phases

### analysis: 1. Camera Kernel⌗

The provided file when extracted contains a bin file that is a linux image. By using binwalk to analyse the file we see the different file sections. The kernel starts at the second section indicated as the OS Kernel Image and includes the lzma compressed data to end at the beginning of the squashfs filesystem. To provide the flag in decimal we minus the header that identifies the firmware image. Flag: <REDACTED_FLAG>

```bash
binwalk demo.bin
```

**Expected:** 2097216 - 64 = 2097152

### analysis: 2. Backups⌗

Based on the binwalk output we can take the root filesystem as the first squashfs filesystem. We can calculate the size as below. To extract it we can use dd command line tool then mount the filesystem. On mounting the filesystem we see the backup folders. Flag: Hackfest{backupa,backupd,backupk}

```bash
dd
if
=
demo.bin skip
=
2097216
 count
=
3473408
 bs
=
1
 of
=
squashfs1
```

**Expected:** 5570624 - 2097216 = 3473408

### analysis: 2. Backups⌗ (command 2)

Based on the binwalk output we can take the root filesystem as the first squashfs filesystem. We can calculate the size as below. To extract it we can use dd command line tool then mount the filesystem. On mounting the filesystem we see the backup folders. Flag: Hackfest{backupa,backupd,backupk}

```bash
sudo mount -t squashfs squashfs1 mount1
```

**Expected:** 5570624 - 2097216 = 3473408

### analysis: 4. Leaky Developer⌗

The rest of the filesystem is inside the jffs2 filesystem that starts offset 6225984 until the end. To extract it we can carve it out using dd. To mount the jffs2 file system, I found the below script to be useful. Once we mount the filesystem as below, there’s a mount.sh file inside the bin directory that shows the folder in the home directory. Flag: <REDACTED_FLAG>

```bash
dd
if
=
demo.bin skip
=
6225984
 bs
=
1
 of
=
jffs
```

**Expected:** shows the folder in the home directory.

### analysis: 4. Leaky Developer⌗ (command 2)

The rest of the filesystem is inside the jffs2 filesystem that starts offset 6225984 until the end. To extract it we can carve it out using dd. To mount the jffs2 file system, I found the below script to be useful. Once we mount the filesystem as below, there’s a mount.sh file inside the bin directory that shows the folder in the home directory. Flag: <REDACTED_FLAG>

```bash
#!/bin/sh

set -e

if

[
 -z
"
$1
"

]
;
then

    echo usage: $0 jffs2_image directory

    exit

fi

if

[
 -z
"
$2
"

]
;
then

    echo usage: $0 jffs2_image directory

    exit

fi

# modprobe mtdcore

modprobe jffs2

SIZE
=
$(
du -h -k $1 | cut -f 1
)

SIZE
=
8192

# 65536

ESIZE
=
$((
 $SIZE
/

6
))

BUFS
=
512

modprobe mtdram
\

 total_size
=
$SIZE
\

 erase_size
=
${
ESIZE
}

\

# writebuf_size=$BUFS

# modprobe mtdchar

modprobe mtdblock

sleep .25

dd
if
=
$1 of
=
/dev/mtd0

mount -t jffs2 /dev/mtdblock0 $2
```

**Expected:** shows the folder in the home directory.

### analysis: 6. Extras⌗

The above solutions were after some analysis of how I believe the challenges we meant to be solved. Initially I did the basic option of extracting the image using binwalk. After this and looking through the resulting directories and some google searches later I found this post that allowed me to quickly answer the questions.

```bash
binwalk -e demo.bin
```

**Expected:** https://research.nccgroup.com/2020/07/31/lights-camera-hacked-an-insight-into-the-world-of-popular-ip-cameras/

### analysis: 7. The Rest⌗

The rest of the challenges in this category were solved by Kelvin.

**Expected:** https://github.com/mystickev/CTFwriteups/tree/Writeups/shehacks-2021

### analysis: 2. Hardcoded⌗

The provided zip file has only two files inside. The config.php is somewhat encrypted. Using this google search I found an article with the decryption method. By running the below command we can get the email from the config.php Flag: <REDACTED_FLAG>

```bash
openssl aes-256-cbc -d -K
3834326434326239383837366635383166306466626566623063643262356333
 -iv
0
 -in config.php > config.php.out
```

**Expected:** https://blog.securityevaluators.com/terramaster-nas-vulnerabilities-discovered-and-exploited-b8e5243e7a63

## Source

- Repository: `url/blog-ikuamike-io-1663746caa`
- Path: `https://blog.ikuamike.io/posts/2021/hackfest-2021-ctf/`
- Commit: ``
- URL: https://blog.ikuamike.io/posts/2021/hackfest-2021-ctf/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
