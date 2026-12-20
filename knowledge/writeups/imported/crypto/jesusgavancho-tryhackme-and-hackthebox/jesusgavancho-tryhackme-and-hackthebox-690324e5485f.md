# Welcome to ABC!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-264A1E058B9FAA6F`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: b3dr0ck.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/b3dr0ck.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Welcome to ABC!.

## Concept

Reproduce the documented solution for Welcome to ABC! and recover the flag.

## Objective

Reproduce the documented solution for Welcome to ABC! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

nmap, socat, python, strings, cyberchef

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** |     Hey, it's Barney. I only figured out nginx so far, what the h3ll is a database?!?
|     Bamm Bamm tried to setup a sql database, but I don't see it running.
|     Looks like it started something else, but I'm not sure how to turn it off...
|     said it was from the toilet and OVER 9000!
|     Need to try and secure
|   HTTPOptions: 
|     HTTP/1.1 200 OK
|     Content-type: text/html
|     Date: Sat, 24 Sep 2022 18:44:11 GMT
|     Connection: close
|     

|     

|     

|     
ABC

|     

|     

|     

|     
Welcome to ABC!

|     
Abbadabba Broadcasting Compandy

|     
We're in the process of building a website! Can you believe this technology exists in bedrock?!?

|     
Barney is helping to setup the server, and he said this info was important...

|     

|     Hey, it's Barney. I only figured out nginx so far, what the h3ll is a database?!?
|     Bamm Bamm tried to setup a sql database, but I don't see it running.
|     Looks like it started something else, but I'm not sure how to turn it off...
|     said it was from the toilet and OVER 9000!
|_    Need to try and secure
| ssl-cert: Subject: commonName=localhost
| Not valid before: 2022-09-24T18:06:15
|_Not valid

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `b3dr0ck.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/b3dr0ck.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
