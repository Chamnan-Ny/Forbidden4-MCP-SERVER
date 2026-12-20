# Rock With The Shark (Misc, 70pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8F68EAEBB37147EA`
> Repository: bl4de/ctf
> Original path: 2016/internetwache_2016/RockWithTheShark_Misc70_writeup.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2016/internetwache_2016/RockWithTheShark_Misc70_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2016
**Difficulty:** 

## Description

The shark won't bite you. Don't worry, it's wired!

## Concept

The shark won't bite you. Don't worry, it's wired!

## Objective

Reproduce the documented solution for Rock With The Shark (Misc, 70pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file, wireshark

## Phases

### exploitation: Solution

We get _pcap_ file with some HTTP transmission. Using Wireshark we can extract _flag.zip_ file, which is secured by password. When we take a look closer at one of HTTP request and response, we find HTTP Basic Authorization header: Base64-encoded credentials (ZmxhZzphenVsY3JlbWE=) are _flag:azulcrema_ Password is valid for _flag.zip_ and we can get _flag.txt_ file with the flag:

Documented artifact:
<REDACTED_FLAG>

**Expected:** GET /flag.zip HTTP/1.1
Host: {target_ip}:8080
Connection: keep-alive
Authorization: Basic ZmxhZzphenVsY3JlbWE=
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/46.0.2490.80 Safari/537.36
DNT: 1
Referer: http://{target_ip}:8080/
Accept-Encoding: gzip, deflate, sdch
Accept-Language: en-US,en;q=0.8,ht;q=0.6

HTTP/1.0 200 OK
Server: servefile/0.4.4 Python/2.7.10
Date: Fri, 13 Nov 2015 18:41:09 GMT
Content-Length: 222
Connection: close
Last-Modified: Fri, 13 Nov 2015 18:41:09 GMT
Content-Type: application/octet-stream
Content-Disposition: attachment; filename="flag.zip"
Content-Transfer-Encoding: binary

PK..
.....x.mG....(...........flag.txtUT	...-FV.-FVux..............;......q.........9.....H.!...	>B.....+:PK......(.......PK....
.....x.mG....(.........................flag.txtUT....-FVux.............PK..........N...z.....

## Source

- Repository: `bl4de/ctf`
- Path: `2016/internetwache_2016/RockWithTheShark_Misc70_writeup.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2016/internetwache_2016/RockWithTheShark_Misc70_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
