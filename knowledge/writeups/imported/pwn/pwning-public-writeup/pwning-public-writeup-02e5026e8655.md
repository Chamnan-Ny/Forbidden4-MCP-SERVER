# misc300 logcenter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B87E3E22ED5FC98`
> Repository: pwning/public-writeup
> Original path: hitcon2016/misc300-logcenter/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/misc300-logcenter/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** Hitcon 2016
**Difficulty:** 

## Description

I build a log server and implement a special function. However, it seems to have a little problem ... nc {target_ip} 22222

## Concept

I build a log server and implement a special function. However, it seems to have a little problem ... nc {target_ip} 22222

## Objective

Reproduce the documented solution for misc300 logcenter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

netcat

## Phases

### analysis: Writeup

We started by comparing the set of files we got, with those that are normally shipped with syslog-ng. We noticed that *libextfuncs.so* is not a normal part of syslog-ng, and it gives us a format-string vulnerability. Once we figured out how to connect to the syslog-ng daemon, we quickly discovered that we do have a format-string vulnerability in the messages we send to the daemon. We can use this to get stack addresses, library addresses, and to read/write to memory. Our plan for exploitation wa

**Expected:** gives us a format-string vulnerability.

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2016/misc300-logcenter/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/misc300-logcenter/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
