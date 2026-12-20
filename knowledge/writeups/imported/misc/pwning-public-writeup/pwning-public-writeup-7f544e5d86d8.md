# misc200 hardtosay

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A0297860A6DC90E`
> Repository: pwning/public-writeup
> Original path: hitcon2015/misc200-hardtosay/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/misc200-hardtosay/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hitcon 2015
**Difficulty:** 

## Description

Ruby on Fails. FLAG1: nc {target_ip} 9001 FLAG2: nc {target_ip} 9002 FLAG3: nc {target_ip} 9003 FLAG4: nc {target_ip} 9004 hard_to_say-151ba63da9ef7f11bcbba93657805f85.rb

## Concept

Ruby on Fails. FLAG1: nc {target_ip} 9001 FLAG2: nc {target_ip} 9002 FLAG3: nc {target_ip} 9003 FLAG4: nc {target_ip} 9004 hard_to_say-151ba63da9ef7f11bcbba93657805f85.rb

## Objective

Reproduce the documented solution for misc200 hardtosay and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat

## Phases

### exploitation: Solution

This cute little Ruby program accepts a *non-alphanumeric* string of a certain maximum length and evals it. So, our goal is just to write some non-alphanumeric Ruby shellcode. There are four problem instances, accepting 1024, 64, 36 and 10 byte inputs respectively and giving 50 points each. Since we want all the flags, we'll just focus on making a 10-byte shellcode. Ruby has the backtick operator ( ) which lets us execute a shell command. Inside the backticks, Ruby also supports standard interpo

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2015/misc200-hardtosay/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/misc200-hardtosay/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
