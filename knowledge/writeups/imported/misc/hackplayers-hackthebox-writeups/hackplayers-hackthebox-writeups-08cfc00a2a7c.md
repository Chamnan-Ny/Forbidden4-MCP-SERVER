# Arctic by Ippsec

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B7C0CFEA69AEAEF`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Arctic/fiti-arctic.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Arctic/fiti-arctic.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

Arctic, windows, nmap, web, searchsploit, metasploit, burpsuite, netcat, unicorn, meterpreter.

## Concept

Arctic, windows, nmap, web, searchsploit, metasploit, burpsuite, netcat, unicorn, meterpreter.

## Objective

Reproduce the documented solution for Arctic by Ippsec and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Arctic, windows, nmap, web, searchsploit, metasploit, burpsuite, netcat, unicorn, meterpreter.

## Tools

nmap, burpsuite, netcat, python, file

## Phases

### analysis: Details

As always, let’s lauch nmap for finding versions (-sV), running save scripts (-sC) and output all formats (-oA). Most interesting result is a non-identified port (8500/tcp) so let’s go to our web browser and see what’s going on. It seems to be a directory listing and, going deeper we find an Administrator webpage: After this, we can assume there is a ColdFusion IDE behind this webpage. It is important to remark that first page ({target_ip}:8500) takes about 30 secs on loading (important fact in

```bash
Msfconsole –r unicorn.rc
```

**Expected:** powershell –w 1 –C

### analysis: Details (command 2)

As always, let’s lauch nmap for finding versions (-sV), running save scripts (-sC) and output all formats (-oA). Most interesting result is a non-identified port (8500/tcp) so let’s go to our web browser and see what’s going on. It seems to be a directory listing and, going deeper we find an Administrator webpage: After this, we can assume there is a ColdFusion IDE behind this webpage. It is important to remark that first page ({target_ip}:8500) takes about 30 secs on loading (important fact in

```bash
python –m SimpleHTTPServer
```

**Expected:** powershell –w 1 –C

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Arctic/fiti-arctic.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Arctic/fiti-arctic.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
