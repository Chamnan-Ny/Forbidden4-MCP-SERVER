# Web2, Web, 200pts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7EC1708A094571D2`
> Repository: bl4de/ctf
> Original path: 2017/nullcon_HackIM_2017/Web2.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2017/nullcon_HackIM_2017/Web2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2017
**Difficulty:** 

## Description

There are two kinds of people in this world. One with all the privileges and the others. Can you get the flag by eating some British biscuit? http://{target_ip}/web200/

## Concept

There are two kinds of people in this world. One with all the privileges and the others. Can you get the flag by eating some British biscuit? http://{target_ip}/web200/

## Objective

Reproduce the documented solution for Web2, Web, 200pts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Phases

### exploitation: Solution

We get a website with register and login form. After registering with username and password stack:stack I logged in and saw the welcome screen: There were two cookies set (u and r). Their values starts from the same string (351e766803). I registered two other users and found that MD5 hashes of username and limited string are added and saved as u and r cookie respectively (those stands for, probably, user and role) For user stack with password stack it was: So the solution was simply to change th

Documented artifact:
u=351e766803fac2a47adace059aff113283a03f6760  //stack
r=351e766803d63c7ede8cb1e1c8db5e51c63fd47cff  //limited

### exploitation: Solution (command 2)

We get a website with register and login form. After registering with username and password stack:stack I logged in and saw the welcome screen: There were two cookies set (u and r). Their values starts from the same string (351e766803). I registered two other users and found that MD5 hashes of username and limited string are added and saved as u and r cookie respectively (those stands for, probably, user and role) For user stack with password stack it was: So the solution was simply to change th

Documented artifact:
u=351e76680321232f297a57a5a743894a0e4a801fc3  //admin
r=351e76680321232f297a57a5a743894a0e4a801fc3  //admin

## Source

- Repository: `bl4de/ctf`
- Path: `2017/nullcon_HackIM_2017/Web2.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2017/nullcon_HackIM_2017/Web2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
