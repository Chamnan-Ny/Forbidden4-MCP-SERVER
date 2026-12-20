# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDE1DC215D83F464`
> Repository: hackthebox/university-ctf-2025
> Original path: forensics/SantaGiveaway/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/forensics/SantaGiveaway/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

Santa Giveaway 4th 12 2025 Prepared By: 0xSh3rl0ck Challenge Author: 0xSh3rl0ck Difficulty: Medium Classification: Official

## Concept

We can start by viewing the full command line arguments of the process from the memory dump using the windows.cmdline.CmdLine plugin. We can also specify the PID of the process, which is 6520, to avoid including information from other processes. As we can see, this shows the full path from which the process is running. Answer: C:\Users\user\AppData\Local\Temp\152c6d54a1\rgbux.exe

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Intermediate knowledge of memory forensics tools and common Volatility plugins.
- Ability to identify malicious processes and loaders in a memory dump.
- Understanding of how persistence mechanisms can be detected through volatile artifacts.

## Tools

file, volatility

## Phases

### analysis: [1/9] During initial compromise, What is the full URL including the installer filename that the victim downloaded to start the compromise?

We can search the cached files using the windows.filescan Plugin, and inside find the Chrome History file: The resulting file though, which is supposed to be an sqlite database, is corrupted: Fortunately we can recover some of it using the following sqlite3 commands: The first one will create an SQL file with the commands to create a database, while the latter executes them. Afterwards, we can examine the database: Examining the urls and downloads tables we find that the user has visited: And do

```bash
$> file file.0xe786d47c1ef0.0xe786d37d7010.DataSectionObject.History.dat
file.0xe786d47c1ef0.0xe786d37d7010.DataSectionObject.History.dat: SQLite 3.x database, last written using SQLite version 3049002, file counter 26, database pages 75, 1st free page 61, free pages 32, cookie 0x21, schema 4, UTF-8, version-valid-for 26

$> sqlite3 file.0xe786d47c1ef0.0xe786d37d7010.DataSectionObject.History.dat
SQLite version 3.51.1 2025-11-28 17:28:25
Enter ".help" for usage hints.
sqlite> .tables
Error: database disk image is malformed
sqlite>
```

**Expected:** 2217:0xe786d47c1ef0     \Users\user\AppData\Local\Google\Chrome\User Data\Default\History
...
sqlite> select * from urls;
[...]
68|http://graveyard.htb:8000/|Directory listing for /|1|1|13408297641744166|0
[...]

### analysis: [1/9] During initial compromise, What is the full URL including the installer filename that the victim downloaded to start the compromise? (command 2)

We can search the cached files using the windows.filescan Plugin, and inside find the Chrome History file: The resulting file though, which is supposed to be an sqlite database, is corrupted: Fortunately we can recover some of it using the following sqlite3 commands: The first one will create an SQL file with the commands to create a database, while the latter executes them. Afterwards, we can examine the database: Examining the urls and downloads tables we find that the user has visited: And do

Documented artifact:
$> sqlite3 file.0xe786d47c1ef0.0xe786d37d7010.DataSectionObject.History.dat ".recover" > recovered.sql
$> sqlite3 History.sqlite < recovered.sql

**Expected:** 2217:0xe786d47c1ef0     \Users\user\AppData\Local\Google\Chrome\User Data\Default\History
...
sqlite> select * from urls;
[...]
68|http://graveyard.htb:8000/|Directory listing for /|1|1|13408297641744166|0
[...]

### analysis: [1/9] During initial compromise, What is the full URL including the installer filename that the victim downloaded to start the compromise? (command 3)

We can search the cached files using the windows.filescan Plugin, and inside find the Chrome History file: The resulting file though, which is supposed to be an sqlite database, is corrupted: Fortunately we can recover some of it using the following sqlite3 commands: The first one will create an SQL file with the commands to create a database, while the latter executes them. Afterwards, we can examine the database: Examining the urls and downloads tables we find that the user has visited: And do

```bash
$> sqlite3 History.sqlite

SQLite version 3.51.1 2025-11-28 17:28:25
Enter ".help" for usage hints.
sqlite> .tables
cluster_keywords          downloads                 segment_usage
cluster_visit_duplicates  downloads_slices          segments
clusters                  downloads_url_chains      urls
clusters_and_visits       history_sync_metadata     visit_source
content_annotations       keyword_search_terms      visited_links
context_annotations       meta                      visits
sqlite>
```

**Expected:** 2217:0xe786d47c1ef0     \Users\user\AppData\Local\Google\Chrome\User Data\Default\History
...
sqlite> select * from urls;
[...]
68|http://graveyard.htb:8000/|Directory listing for /|1|1|13408297641744166|0
[...]

### analysis: [2/9] What date(time) did the user initiated the download? (UTC Time: YYYY-MM-DD hh:mm:ss)

If we describe the downloads table we can see there exists a start_time column that represents microseconds from Windows Epoch. We can covert it using: Answer: 2025-11-22 15:07:23

**Expected:** sqlite> SELECT datetime((start_time / 1000000) - 11644473600, 'unixepoch'), current_path from downloads;
[...]
2025-11-22 15:07:23|C:\Users\user\Downloads\DiscordGiveaway.exe

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `forensics/SantaGiveaway/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/forensics/SantaGiveaway/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
