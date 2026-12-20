# Cody's First Blog - FLAG2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-893D18BC5B3F3387`
> Repository: testert1ng/hacker101-ctf
> Original path: codys_first_blog/flag2/README.md
> Source: https://github.com/testert1ng/hacker101-ctf/blob/dabdea75ac6d72ae5796e5809f4a9330ff9ec301/codys_first_blog/flag2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hacker 101 CTF
**Difficulty:** 

## Description

Try modify the url http://127.0.0.1/xxxxxxxxxx/?page=admin.inc To http://127.0.0.1/xxxxxxxxxx/?page=index The error shows So it will append .php at the end and execute the file.

## Concept

Try modify the url http://127.0.0.1/xxxxxxxxxx/?page=admin.inc To http://127.0.0.1/xxxxxxxxxx/?page=index The error shows So it will append .php at the end and execute the file.

## Objective

Reproduce the documented solution for Cody's First Blog - FLAG2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x00 Modifiy URL Parameter
- 0x02 Read File
- 0x02 Read File (command 2)

## Tools

file

## Phases

### analysis: 0x00 Modifiy URL Parameter

Try modify the url http://127.0.0.1/xxxxxxxxxx/?page=admin.inc To http://127.0.0.1/xxxxxxxxxx/?page=index The error shows So it will append .php at the end and execute the file.

**Expected:** Fatal error: Allowed memory size of 134217728 bytes exhausted (tried to allocate 16384 bytes) in /app/index.php on line 20

### analysis: 0x02 Read File

Add a new comment to read index.php. // ^FLAG^{FLAG2}$FLAG$ mysql_connect("localhost", "root", ""); mysql_select_db("level4"); $page = isset($_GET['page']) ? $_GET['page'] : 'home.inc'; if(strpos($page, ':') !== false && substr($page, 0, 5) !== "http:") $page = "home.inc"; if(isset($_POST['body'])) { mysql_query("INSERT INTO comments (page, body, approved) VALUES ('" . mysql_real_escape_string($page) . "', '" . mysql_real_escape_string($_POST['body']) . "', 0)"); if(strpos($_POST['body'], '^FLAG

Documented artifact:
And approve it in admin page.

## 0x03 FLAG

Press **F12** to check the source again.

It print out the whole index.php file.

### analysis: 0x02 Read File (command 2)

Add a new comment to read index.php. // ^FLAG^{FLAG2}$FLAG$ mysql_connect("localhost", "root", ""); mysql_select_db("level4"); $page = isset($_GET['page']) ? $_GET['page'] : 'home.inc'; if(strpos($page, ':') !== false && substr($page, 0, 5) !== "http:") $page = "home.inc"; if(isset($_POST['body'])) { mysql_query("INSERT INTO comments (page, body, approved) VALUES ('" . mysql_real_escape_string($page) . "', '" . mysql_real_escape_string($_POST['body']) . "', 0)"); if(strpos($_POST['body'], '^FLAG

## Source

- Repository: `testert1ng/hacker101-ctf`
- Path: `codys_first_blog/flag2/README.md`
- Commit: `dabdea75ac6d72ae5796e5809f4a9330ff9ec301`
- URL: https://github.com/testert1ng/hacker101-ctf/blob/dabdea75ac6d72ae5796e5809f4a9330ff9ec301/codys_first_blog/flag2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
