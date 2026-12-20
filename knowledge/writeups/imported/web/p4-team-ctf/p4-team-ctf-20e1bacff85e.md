# rotten uploader

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9CCE817B713F0DEB`
> Repository: p4-team/ctf
> Original path: 2016-09-05-tokyo-mma/rotten_uploader/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-05-tokyo-mma/rotten_uploader/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** 2016 09 05 Tokyo Mma
**Difficulty:** 

## Description

ENG PL In the task we get access to file uploader service. Uploading is disabled and we can only download files already there. There is a simple Path-Traversal in the GET parameter so we can actually download all the files, including index.php and download.php by using ../index.php. Index reveals that there is file_list.php file, and download.php blacklists is: So it seems there might be something interesting there! We need to somehow provide the file name in a way that it does not contain file_list but can be read by readfile. We checked the server headers and surprisingly there was no indication that it's a unix machine. And on windows there is the old backward compatilibity for file names

## Concept

ENG PL In the task we get access to file uploader service. Uploading is disabled and we can only download files already there. There is a simple Path-Traversal in the GET parameter so we can actually download all the files, including index.php and download.php by using ../index.php. Index reveals that there is file_list.php file, and download.php blacklists is: So it seems there might be something interesting there! We need to somehow provide the file name in a way that it does not contain file_list but can be read by readfile. We checked the server headers and surprisingly there was no indication that it's a unix machine. And on windows there is the old backward compatilibity for file names

## Objective

Reproduce the documented solution for rotten uploader and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Rotten Uploader (Web, 150p)
- Rotten Uploader (Web, 150p) (command 2)

## Tools

file

## Phases

### exploitation: Rotten Uploader (Web, 150p)

ENG PL In the task we get access to file uploader service. Uploading is disabled and we can only download files already there. There is a simple Path-Traversal in the GET parameter so we can actually download all the files, including index.php and download.php by using ../index.php. Index reveals that there is file_list.php file, and download.php blacklists is: So it seems there might be something interesting there! We need to somehow provide the file name in a way that it does not contain file_

**Expected:** <?php
$files = [
  [FALSE, 1, 'test.cpp', 1135, 'test.cpp'],
  [FALSE, 2, 'test.c', 74, 'test.c'],
  [TRUE, 3, 'flag_c82e41f5bb7c8d4b947c9586444578ade88fe0d7', 35, 'flag_c82e41f5bb7c8d4b947c9586444578ade88fe0d7'],
  [FALSE, 4, 'test.rb', 1446, 'test.rb'],
];
...
<?php
$files = [
  [FALSE, 1, 'test.cpp', 1135, 'test.cpp'],
  [FALSE, 2, 'test.c', 74, 'test.c'],
  [TRUE, 3, 'flag_c82e41f5bb7c8d4b947c9586444578ade88fe0d7', 35, 'flag_c82e41f5bb7c8d4b947c9586444578ade88fe0d7'],
  [FALSE, 4, 'test.rb', 1446, 'test.rb'],
];

### exploitation: Rotten Uploader (Web, 150p) (command 2)

ENG PL In the task we get access to file uploader service. Uploading is disabled and we can only download files already there. There is a simple Path-Traversal in the GET parameter so we can actually download all the files, including index.php and download.php by using ../index.php. Index reveals that there is file_list.php file, and download.php blacklists is: So it seems there might be something interesting there! We need to somehow provide the file name in a way that it does not contain file_

**Expected:** <?php
$files = [
  [FALSE, 1, 'test.cpp', 1135, 'test.cpp'],
  [FALSE, 2, 'test.c', 74, 'test.c'],
  [TRUE, 3, 'flag_c82e41f5bb7c8d4b947c9586444578ade88fe0d7', 35, 'flag_c82e41f5bb7c8d4b947c9586444578ade88fe0d7'],
  [FALSE, 4, 'test.rb', 1446, 'test.rb'],
];
...
<?php
$files = [
  [FALSE, 1, 'test.cpp', 1135, 'test.cpp'],
  [FALSE, 2, 'test.c', 74, 'test.c'],
  [TRUE, 3, 'flag_c82e41f5bb7c8d4b947c9586444578ade88fe0d7', 35, 'flag_c82e41f5bb7c8d4b947c9586444578ade88fe0d7'],
  [FALSE, 4, 'test.rb', 1446, 'test.rb'],
];

## Source

- Repository: `p4-team/ctf`
- Path: `2016-09-05-tokyo-mma/rotten_uploader/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-05-tokyo-mma/rotten_uploader/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
