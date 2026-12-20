# FBI WARNING

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1BD273EB4F7D609E`
> Repository: perfectblue/ctf-writeups
> Original path: 2021/hitcon-ctf-2021/fbi_warning/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2021/hitcon-ctf-2021/fbi_warning/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021
**Difficulty:** 

## Description

Public 2021 write-up for FBI WARNING.

## Concept

Reproduce the documented solution for FBI WARNING and recover the flag.

## Objective

Reproduce the documented solution for FBI WARNING and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Please help FBI to arrest Ωrange!
(Flag format: <REDACTED_FLAG>
(Hint: The prefix of the IP address is 219)

http://{target_ip}/

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
FBI was hacked Name Ωrange 21/12/03(金)22:14 ID:ueyUrcwA No.2   [返信]

    I have hacked FBI and dump the DB here.
    https://tinyurl.com/fbi-hack

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```php
ID:".substr(crypt(md5($_SERVER["REMOTE_ADDR"].IDSEED.gmdate("Ymd", $time+9*60*60)),'id'),-8)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```php
define("IDSEED", 'idの種');
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2021/hitcon-ctf-2021/fbi_warning/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2021/hitcon-ctf-2021/fbi_warning/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
