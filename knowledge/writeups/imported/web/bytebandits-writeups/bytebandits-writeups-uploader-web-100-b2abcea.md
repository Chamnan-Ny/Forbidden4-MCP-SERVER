# Uploader (web-100)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36AD5C2DB36E5925`
> Repository: ByteBandits/writeups
> Original path: mma-ctf-2015/web/uploader/chaitan94/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/mma-ctf-2015/web/uploader/chaitan94/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Mma CTF 2015
**Difficulty:** 

## Description

Public mma ctf 2015 write-up for Uploader (web-100).

## Concept

Reproduce the documented solution for Uploader (web-100) and recover the flag.

## Objective

Reproduce the documented solution for Uploader (web-100) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```php
<?php echo 'Hello world!';
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```php
<? echo 'Hello world!';
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
#!/usr/bin/php -r
echo 'Hello world!';
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```php
<<?? echo 'Hello world!';
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```php
echo('Hello world!');
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```php
echo('Hello world!');
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `mma-ctf-2015/web/uploader/chaitan94/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/mma-ctf-2015/web/uploader/chaitan94/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
