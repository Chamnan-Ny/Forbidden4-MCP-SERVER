# CSAW CTF 2014: Fluffy No More

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA125E988F7F0A8D`
> Repository: ctfs/write-ups-2014
> Original path: csaw-ctf-2014/fluffy-no-more/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/fluffy-no-more/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** CSAW CTF 2014
**Difficulty:** 

## Description

As its extension suggests, the provided CSAW2014-FluffyNoMore-v0.1.tar.bz2 file is a bzip2-compressed tarball: Let’s extract it: Oh, it contains more tarballs! Let’s extract those as well: Viewing logs.tar.bz2-extracted/var/log/auth.log reveals an interesting entry: Someone with root access to the server edited the web-exposed /wp-content/themes/twentythirteen/js/html5.js file. Reviewing the file’s contents (webroot.tar.bz2-extracted/var/www/html/wp-content/themes/twentythirteen/js/html5.js), it’s clear that some malicious JavaScript code was inserted. The above script is equivalent to the following: Let’s download the analytics.js file so we can take a look at it: The file consists of minif

## Concept

As its extension suggests, the provided CSAW2014-FluffyNoMore-v0.1.tar.bz2 file is a bzip2-compressed tarball: Let’s extract it: Oh, it contains more tarballs! Let’s extract those as well: Viewing logs.tar.bz2-extracted/var/log/auth.log reveals an interesting entry: Someone with root access to the server edited the web-exposed /wp-content/themes/twentythirteen/js/html5.js file. Reviewing the file’s contents (webroot.tar.bz2-extracted/var/www/html/wp-content/themes/twentythirteen/js/html5.js), it’s clear that some malicious JavaScript code was inserted. The above script is equivalent to the following: Let’s download the analytics.js file so we can take a look at it: The file consists of minif

## Objective

Reproduce the documented solution for CSAW CTF 2014: Fluffy No More and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

wget, file

## Phases

### analysis: Write-up

As its extension suggests, the provided CSAW2014-FluffyNoMore-v0.1.tar.bz2 file is a bzip2-compressed tarball: Let’s extract it: Oh, it contains more tarballs! Let’s extract those as well: Viewing logs.tar.bz2-extracted/var/log/auth.log reveals an interesting entry: Someone with root access to the server edited the web-exposed /wp-content/themes/twentythirteen/js/html5.js file. Reviewing the file’s contents (webroot.tar.bz2-extracted/var/www/html/wp-content/themes/twentythirteen/js/html5.js), it

```bash
file CSAW2014-FluffyNoMore-v0.1.tar.bz2
CSAW2014-FluffyNoMore-v0.1.tar.bz2: bzip2 compressed data, block size = 900k
```

**Expected:** reveals an interesting entry: Someone with root access to the server edited the web-exposed /wp-content/themes/twentythirteen/js/html5.

### analysis: Write-up (command 2)

As its extension suggests, the provided CSAW2014-FluffyNoMore-v0.1.tar.bz2 file is a bzip2-compressed tarball: Let’s extract it: Oh, it contains more tarballs! Let’s extract those as well: Viewing logs.tar.bz2-extracted/var/log/auth.log reveals an interesting entry: Someone with root access to the server edited the web-exposed /wp-content/themes/twentythirteen/js/html5.js file. Reviewing the file’s contents (webroot.tar.bz2-extracted/var/www/html/wp-content/themes/twentythirteen/js/html5.js), it

```bash
tar xjfv CSAW2014-FluffyNoMore-v0.1.tar.bz2
x CSAW2014-FluffyNoMore-v0.1/
x CSAW2014-FluffyNoMore-v0.1/etc_directory.tar.bz2
x CSAW2014-FluffyNoMore-v0.1/logs.tar.bz2
x CSAW2014-FluffyNoMore-v0.1/mysql_backup.sql.bz2
x CSAW2014-FluffyNoMore-v0.1/webroot.tar.bz2
```

**Expected:** reveals an interesting entry: Someone with root access to the server edited the web-exposed /wp-content/themes/twentythirteen/js/html5.

### analysis: Write-up (command 3)

As its extension suggests, the provided CSAW2014-FluffyNoMore-v0.1.tar.bz2 file is a bzip2-compressed tarball: Let’s extract it: Oh, it contains more tarballs! Let’s extract those as well: Viewing logs.tar.bz2-extracted/var/log/auth.log reveals an interesting entry: Someone with root access to the server edited the web-exposed /wp-content/themes/twentythirteen/js/html5.js file. Reviewing the file’s contents (webroot.tar.bz2-extracted/var/www/html/wp-content/themes/twentythirteen/js/html5.js), it

```bash
cd CSAW2014-FluffyNoMore-v0.1

for file in *.tar.bz2; do mkdir -p "${file}-extracted"; tar --directory "${file}-extracted" -xjf "${file}"; done
```

**Expected:** reveals an interesting entry: Someone with root access to the server edited the web-exposed /wp-content/themes/twentythirteen/js/html5.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `csaw-ctf-2014/fluffy-no-more/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/fluffy-no-more/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
