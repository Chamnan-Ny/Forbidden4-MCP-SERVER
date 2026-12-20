# Web1, Web, 100pts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-545893B102183EF5`
> Repository: bl4de/ctf
> Original path: 2017/nullcon_HackIM_2017/Web1.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2017/nullcon_HackIM_2017/Web1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2017
**Difficulty:** 

## Description

Chris Martin wants to go home. Can you help him get there as soon as possible? http://{target_ip}/web100/

## Concept

Chris Martin wants to go home. Can you help him get there as soon as possible? http://{target_ip}/web100/

## Objective

Reproduce the documented solution for Web1, Web, 100pts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

We get simple page with login form. When I've tried to login, message about some strange error occured: Also, in the HTML source, there was Base64 string hidden at the bottom of the page: Time to collect all the crumbs together: Chris Martin (from challenge description) is co-founder and a lead of Coldplay band we have to help him to get home there is (probably) a table in database where hostname and IP are logged First, I've tried classic SQL Injection in login form. It did not work and nothing

Documented artifact:
POST /web100/ HTTP/1.1
Host: {target_ip}
Content-Length: 27
Cache-Control: max-age=0
Origin: http://{target_ip}
Upgrade-Insecure-Requests: 1
User-Agent: Stack
X-Forwarded-For: 127.0.0.1
Content-Type: application/x-www-form-urlencoded
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8
Referer: http://{target_ip}/web100/
Accept-Language: pl-PL,pl;q=0.8,en-US;q=0.6,en;q=0.4
Connection: close

## Source

- Repository: `bl4de/ctf`
- Path: `2017/nullcon_HackIM_2017/Web1.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2017/nullcon_HackIM_2017/Web1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
