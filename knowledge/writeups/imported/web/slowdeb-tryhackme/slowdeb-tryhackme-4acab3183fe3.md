# Sweettooth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-372C832B51AC16FE`
> Repository: Slowdeb/Tryhackme
> Original path: Sweettooth.md
> Source: https://github.com/Slowdeb/Tryhackme/blob/807db1d1d877ac045e0523a5e2aa5c4c3f273452/Sweettooth.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** Unknown
**Difficulty:** medium

## Description

Public write-up for Sweettooth.

## Concept

Reproduce the documented solution for Sweettooth and recover the flag.

## Objective

Reproduce the documented solution for Sweettooth and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

nmap, curl, wget, netcat, socat, python, file, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
nmap -sV -sC -p- sweettooth.thm -oN nmap.txt

-sV → Probe open ports to determine service
-sC → Scan using the default set of scripts
-p- → Scan all ports
-oN → Save the ouput of the scan in a file
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
curl http://influxDb:8086/debug/requests
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Type database name to access it, example: tanks
To exit that database just write “exit”
To display the contents of the database : SHOW measurements
To select any columns from tables or database: SELECT * FROM (database/table)

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** SHOW measurements
SELECT * FROM water_tank

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** Type "mixer" to select database
SELECT * FROM mixer_stats

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** SELECT * FROM ssh

## Source

- Repository: `Slowdeb/Tryhackme`
- Path: `Sweettooth.md`
- Commit: `807db1d1d877ac045e0523a5e2aa5c4c3f273452`
- URL: https://github.com/Slowdeb/Tryhackme/blob/807db1d1d877ac045e0523a5e2aa5c4c3f273452/Sweettooth.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
