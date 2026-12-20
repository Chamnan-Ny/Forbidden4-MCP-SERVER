# Freshen uploader (web)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0E92967078E116F`
> Repository: p4-team/ctf
> Original path: 2017-09-02-tokyo/web_uploader/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-02-tokyo/web_uploader/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** 2017 09 02 Tokyo
**Difficulty:** 

## Description

PL It was a basic 2-stage web task. We get link to a webpage which is supposed to be some uploader service, but upload is disabled. We can see 3 uploaded files and we can dowload them. Download link is for example: fup.chal.ctf.westerns.tokyo/download.php?f=6a92b449761226434f5fce6c8e87295a We instantly get interested in the GET parameter f and what exactly it might mean. It looks like some kind of hash, but it's always a good idea to play a little bit with those, just to verify what they might be. It turns out that in fact the parameter is not some hash stored in DB, but simply a file name! We can pass ../index.php and download the index file for example. The only interesting part in index.p

## Concept

PL It was a basic 2-stage web task. We get link to a webpage which is supposed to be some uploader service, but upload is disabled. We can see 3 uploaded files and we can dowload them. Download link is for example: fup.chal.ctf.westerns.tokyo/download.php?f=6a92b449761226434f5fce6c8e87295a We instantly get interested in the GET parameter f and what exactly it might mean. It looks like some kind of hash, but it's always a good idea to play a little bit with those, just to verify what they might be. It turns out that in fact the parameter is not some hash stored in DB, but simply a file name! We can pass ../index.php and download the index file for example. The only interesting part in index.p

## Objective

Reproduce the documented solution for Freshen uploader (web) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- ENG (command 2)

## Tools

file

## Phases

### analysis: ENG

PL It was a basic 2-stage web task. We get link to a webpage which is supposed to be some uploader service, but upload is disabled. We can see 3 uploaded files and we can dowload them. Download link is for example: fup.chal.ctf.westerns.tokyo/download.php?f=6a92b449761226434f5fce6c8e87295a We instantly get interested in the GET parameter f and what exactly it might mean. It looks like some kind of hash, but it's always a good idea to play a little bit with those, just to verify what they might b

```php
include('file_list.php');
```

**Expected:** returns, it is the start index at which given string contains the target string.

### analysis: ENG (command 2)

PL It was a basic 2-stage web task. We get link to a webpage which is supposed to be some uploader service, but upload is disabled. We can see 3 uploaded files and we can dowload them. Download link is for example: fup.chal.ctf.westerns.tokyo/download.php?f=6a92b449761226434f5fce6c8e87295a We instantly get interested in the GET parameter f and what exactly it might mean. It looks like some kind of hash, but it's always a good idea to play a little bit with those, just to verify what they might b

```php
$filename = $_GET['f'];
if(stripos($filename, 'file_list') != false) die();
header("Contest-Type: application/octet-stream");
header("Content-Disposition: attachment; filename='$filename'");
readfile("uploads/$filename");
```

**Expected:** returns, it is the start index at which given string contains the target string.

## Source

- Repository: `p4-team/ctf`
- Path: `2017-09-02-tokyo/web_uploader/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-02-tokyo/web_uploader/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
