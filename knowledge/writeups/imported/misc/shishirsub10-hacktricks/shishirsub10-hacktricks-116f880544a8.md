# Memcache Commands

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D24BD19EFAA9C377`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/11211-memcache/memcache-commands.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/11211-memcache/memcache-commands.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

From https://lzone.de/cheat-sheet/memcached The supported commands (the official ones and some unofficial) are documented in the doc/protocol.txt document. Sadly the syntax description isn’t really clear and a simple help command listing the existing commands would be much better. Here is an overview of the commands you can find in the source (as of 19.08.2016):

## Concept

From https://lzone.de/cheat-sheet/memcached The supported commands (the official ones and some unofficial) are documented in the doc/protocol.txt document. Sadly the syntax description isn’t really clear and a simple help command listing the existing commands would be much better. Here is an overview of the commands you can find in the source (as of 19.08.2016):

## Objective

Reproduce the documented solution for Memcache Commands and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Traffic Statistics
- Memory Statistics
- Which Keys Are Used?

## Tools

netcat

## Phases

### analysis: Traffic Statistics

You can query the current traffic statistics using the command You will get a listing which serves the number of connections, bytes in/out and much more. Example Output:

Documented artifact:
STAT pid 14868
STAT uptime 175931
STAT time 1220540125
STAT version 1.2.2
STAT pointer_size 32
STAT rusage_user 620.299700
STAT rusage_system 1545.703017
STAT curr_items 228
STAT total_items 779
STAT bytes 15525
STAT curr_connections 92
STAT total_connections 1740
STAT connection_structures 165
STAT cmd_get 7411
STAT cmd_set 28445156
STAT get_hits 5183
STAT get_misses 2228
STAT evictions 0
STAT bytes_read 2112768087
STAT bytes_written 1000038245
STAT limit_maxbytes 52428800
STAT threads 1
END

**Expected:** stats

### analysis: Memory Statistics

You can query the current memory statistics using Example Output: If you are unsure if you have enough memory for your memcached instance always look out for the “evictions” counters given by the “stats” command. If you have enough memory for the instance the “evictions” counter should be 0 or at least not increasing.

**Expected:** stats slabs
...
STAT 1:chunk_size 80
STAT 1:chunks_per_page 13107
STAT 1:total_pages 1
STAT 1:total_chunks 13107
STAT 1:used_chunks 13106
STAT 1:free_chunks 1
STAT 1:free_chunks_end 12886
STAT 2:chunk_size 100
STAT 2:chunks_per_page 10485
STAT 2:total_pages 1
STAT 2:total_chunks 10485
STAT 2:used_chunks 10484
STAT 2:free_chunks 1
STAT 2:free_chunks_end 10477
[...]
STAT active_slabs 3
STAT total_malloced 3145436
END

### analysis: Which Keys Are Used?

There is no builtin function to directly determine the current set of keys. However you can use the command to determine how many keys do exist. This at least helps to see if any keys are used. To dump the key names from a PHP script that already does the memcache access you can use the PHP code from 100days.de. {% embed url="https://websec.nl/" %} Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company a

**Expected:** stats items
...
stats items
STAT items:1:number 220
STAT items:1:age 83095
STAT items:2:number 7
STAT items:2:age 1405
[...]
END

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/11211-memcache/memcache-commands.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/11211-memcache/memcache-commands.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
