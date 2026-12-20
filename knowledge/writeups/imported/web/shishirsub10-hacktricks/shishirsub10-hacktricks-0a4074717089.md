# LFI2RCE via Eternal waiting

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D49A3AC1C53865EC`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/file-inclusion/lfi2rce-via-eternal-waiting.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/file-inclusion/lfi2rce-via-eternal-waiting.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Unknown
**Difficulty:** 

## Description

By default when a file is uploaded to PHP (even if it isn't expecting it), it will generate a temporary file in /tmp with a name such as php[a-zA-Z0-9]{6}, although I have seen some docker images where the generated files don't contain digits. In a local file inclusion, if you manage to include that uploaded file, you will get RCE. Note that by default PHP only allows to upload 20 files in a single request (set in /etc/php//apache2/php.ini): Also, the number of potential filenames are 62\*62\*62\*62\*62\*62 = 56800235584

## Concept

By default when a file is uploaded to PHP (even if it isn't expecting it), it will generate a temporary file in /tmp with a name such as php[a-zA-Z0-9]{6}, although I have seen some docker images where the generated files don't contain digits. In a local file inclusion, if you manage to include that uploaded file, you will get RCE. Note that by default PHP only allows to upload 20 files in a single request (set in /etc/php//apache2/php.ini): Also, the number of potential filenames are 62\*62\*62\*62\*62\*62 = 56800235584

## Objective

Reproduce the documented solution for LFI2RCE via Eternal waiting and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Other techniques relies in attacking PHP protocols (you won't be able if you only control the last part of the path), disclosing the path of the file, abusing expected files, or ma
- This technique is very similar to the last one but without needed to find a zero day.

## Tools

file, docker

## Phases

### analysis: Basic Information

By default when a file is uploaded to PHP (even if it isn't expecting it), it will generate a temporary file in /tmp with a name such as php[a-zA-Z0-9]{6}, although I have seen some docker images where the generated files don't contain digits. In a local file inclusion, if you manage to include that uploaded file, you will get RCE. Note that by default PHP only allows to upload 20 files in a single request (set in /etc/php//apache2/php.ini): Also, the number of potential filenames are 62\*62\*62

Documented artifact:
; Maximum number of files that can be uploaded via a single request
max_file_uploads = 20

### analysis: Eternal wait technique

In this technique we only need to control a relative path. If we manage to upload files and make the LFI never end, we will have "enough time" to brute-force uploaded files and find any of the ones uploaded. Pros of this technique: You just need to control a relative path inside an include Doesn't require nginx or unexpected level of access to log files Doesn't require a 0 day to cause a segmentation fault Doesn't require a path disclosure The main problems of this technique are: Need a specific

```bash
php -a # open php cli
include("/sys/kernel/security/apparmor/revision");
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/file-inclusion/lfi2rce-via-eternal-waiting.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/file-inclusion/lfi2rce-via-eternal-waiting.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
