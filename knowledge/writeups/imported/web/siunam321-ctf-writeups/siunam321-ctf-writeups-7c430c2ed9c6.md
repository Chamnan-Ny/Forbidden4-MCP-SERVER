# All Inclusive

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E2C4928630DB3C74`
> Repository: siunam321/CTF-Writeups
> Original path: GuidePoint-Security-Oct27-2022/Web/All-Inclusive/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/GuidePoint-Security-Oct27-2022/Web/All-Inclusive/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** GuidePoint Security Oct 27 2022
**Difficulty:** 

## Description

Overall difficulty for me: Very easy In this challenge, we can start a docker instance:

## Concept

Overall difficulty for me: Very easy In this challenge, we can start a docker instance:

## Objective

Reproduce the documented solution for All Inclusive and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

gobuster, dirb, file, docker

## Phases

### flag_recovery: Find the flag

Home page: View-Source: Hmm... We're missing a GET parameter: SPOT? Let's provide that in the index.php. Oh! We can include files! Let's use base64 PHP wrapper to find the source code of index.php! Copy and decode that: index.php: Nothing weird in here... Hmm... Let's enumerat hidden PHP file via gobuster: Found flag.php!! Let's use that Local File Inclusion (LFI) vulnerablilty to get the flag!

Documented artifact:
┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/All-Inclusive]
└─# subl index.b64

┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/All-Inclusive]
└─# cat index.b64 | base64 -d > index.php

**Expected:** ┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/All-Inclusive]
└─# gobuster dir -u http://{target_ip}:59529/ -w /usr/share/wordlists/dirb/common.txt -t 100 -x php
[...]
/flag.php             (Status: 403) [Size: 281]
[...]

### flag_recovery: Find the flag (command 2)

Home page: View-Source: Hmm... We're missing a GET parameter: SPOT? Let's provide that in the index.php. Oh! We can include files! Let's use base64 PHP wrapper to find the source code of index.php! Copy and decode that: index.php: Nothing weird in here... Hmm... Let's enumerat hidden PHP file via gobuster: Found flag.php!! Let's use that Local File Inclusion (LFI) vulnerablilty to get the flag!

```php
";
}
?>
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/All-Inclusive]
└─# gobuster dir -u http://{target_ip}:59529/ -w /usr/share/wordlists/dirb/common.txt -t 100 -x php
[...]
/flag.php             (Status: 403) [Size: 281]
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `GuidePoint-Security-Oct27-2022/Web/All-Inclusive/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/GuidePoint-Security-Oct27-2022/Web/All-Inclusive/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
