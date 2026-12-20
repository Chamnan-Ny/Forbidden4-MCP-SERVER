# Th3Jackers CTF 2015: Don't wast your time

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F97C6E0A69A89771`
> Repository: ctfs/write-ups-2015
> Original path: th3jackers-ctf-2015/web/web300/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/web/web300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Th 3 Jackers CTF 2015
**Difficulty:** 

## Description

by polym Besides a question of the best command-line text editor, the given homepage had a HTML comment with a base64 encoded message in it: RWRpdGVkIGJ5IGphY2tzdG9uZSB1c2luZyBuYW5vIGVkaXRvcg== Decoding this text with echo 'RWRpdGVkIGJ5IGphY2tzdG9uZSB1c2luZyBuYW5vIGVkaXRvcg==' | base64 --decode, we get Edited by jackstone using nano editor. After trying to access several nano config files *.nanorc, nano backup files index.php~, *.nanorc~ and other files .htaccess, robots.txt, we are reading about nano's emergency file extension .save. When applying this extension to index.php and accessing {target_ip}:3117/index.php.save, we are getting this php file. Understanding this php file leads us to

## Concept

by polym Besides a question of the best command-line text editor, the given homepage had a HTML comment with a base64 encoded message in it: RWRpdGVkIGJ5IGphY2tzdG9uZSB1c2luZyBuYW5vIGVkaXRvcg== Decoding this text with echo 'RWRpdGVkIGJ5IGphY2tzdG9uZSB1c2luZyBuYW5vIGVkaXRvcg==' | base64 --decode, we get Edited by jackstone using nano editor. After trying to access several nano config files *.nanorc, nano backup files index.php~, *.nanorc~ and other files .htaccess, robots.txt, we are reading about nano's emergency file extension .save. When applying this extension to index.php and accessing {target_ip}:3117/index.php.save, we are getting this php file. Understanding this php file leads us to

## Objective

Reproduce the documented solution for Th3Jackers CTF 2015: Don't wast your time and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

wget, file

## Phases

### analysis: Write-up

by polym Besides a question of the best command-line text editor, the given homepage had a HTML comment with a base64 encoded message in it: RWRpdGVkIGJ5IGphY2tzdG9uZSB1c2luZyBuYW5vIGVkaXRvcg== Decoding this text with echo 'RWRpdGVkIGJ5IGphY2tzdG9uZSB1c2luZyBuYW5vIGVkaXRvcg==' | base64 --decode, we get Edited by jackstone using nano editor. After trying to access several nano config files *.nanorc, nano backup files index.php~, *.nanorc~ and other files .htaccess, robots.txt, we are reading abou

```bash
grep -o ....... rockyou.txt | while read pw; do wget -qO- "http://{target_ip}:3177/?passphase=$pw" & done | grep -v 'incorrect'

TODO: Correct flag?
```

**Expected:** returns incorrect instead of nop.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `th3jackers-ctf-2015/web/web300/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/web/web300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
