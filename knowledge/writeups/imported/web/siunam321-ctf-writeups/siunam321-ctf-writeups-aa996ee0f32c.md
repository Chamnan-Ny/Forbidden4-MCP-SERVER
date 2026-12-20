# Docker Web

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-092403F2B0C50DDF`
> Repository: siunam321/CTF-Writeups
> Original path: VU-Cyberthon-2023/Web-Exploitation/Docker-Web/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/VU-Cyberthon-2023/Web-Exploitation/Docker-Web/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** VU Cyberthon 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Objective

Reproduce the documented solution for Docker Web and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Tools

file, docker

## Phases

### enumeration: Enumeration

In this challenge, we can download a file: It's a TAR archive file, we can extract it via tar: As you can see, it's a Linux file system. However, I have no idea what to do next...

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Web/Docker-Web)-[2023.02.25|16:20:44(HKT)]
└> file Task-docker.tar
Task-docker.tar: POSIX tar archive
```

**Expected:** ┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Web/Docker-Web)-[2023.02.25|16:22:32(HKT)]
└> tar -xvf Task-docker.tar
[...]

┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Web/Docker-Web)-[2023.02.25|16:22:41(HKT)]
└> ls -lah            
total 227M
drwxr-xr-x 17 siunam nam 4.0K Feb 25 16:22 .
drwxr-xr-x  4 siunam nam 4.0K Feb 25 16:20 ..
lrwxrwxrwx  1 siunam nam    7 Nov 30 10:04 bin -> usr/bin
drwxr-xr-x  2 siunam nam 4.0K Apr 18  2022 boot
drwxr-xr-x  4 siunam nam 4.0K Jan 30 15:06 dev
-rwxr-xr-x  1 siunam nam    0 Jan 30 15:06 .dockerenv
drwxr-xr-x 38 siunam nam 4.0K Jan 30 15:06 etc
drwxr-xr-x  2 siunam nam 4.0K Apr 18  2022 home
lrwxrwxrwx  1 siunam nam    7 Nov 30 10:04 lib -> usr/lib
lrwxrwxrwx  1 siunam nam    9 Nov 30 10:04 lib32 -> usr/lib32
lrwxrwxrwx  1 siunam nam    9 Nov 30 10:04 lib64 -> usr/lib64
lrwxrwxrwx  1 siunam nam   10 Nov 30 10:04 libx32 -> usr/libx32
drwxr-xr-x  2 siunam nam 4.0K Nov 30 10:04 media
drwxr-xr-x  2 siunam nam 4.0K Nov 30 10:04 mnt
drwxr-xr-x  2 siunam nam 4.0

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `VU-Cyberthon-2023/Web-Exploitation/Docker-Web/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/VU-Cyberthon-2023/Web-Exploitation/Docker-Web/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
