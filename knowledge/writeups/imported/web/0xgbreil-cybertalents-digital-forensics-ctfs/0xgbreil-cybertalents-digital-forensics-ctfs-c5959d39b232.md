# The NGX Challenge Description

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0E03D4FB21C4F9AF`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/The NGX/The NGX.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/The%20NGX/The%20NGX.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

The challenge is about a server that was compromised, and our goal is to check what happened by analyzing the web server logs. First We will start the machine.

## Concept

The challenge is about a server that was compromised, and our goal is to check what happened by analyzing the web server logs. First We will start the machine.

## Objective

Reproduce the documented solution for The NGX Challenge Description and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Finding the Web Server Logs
- Finding the Web Server Logs (command 2)
- Analyzing the Access Log
- Final Flag

## Tools

file, responder

## Phases

### analysis: Finding the Web Server Logs

First, we check the current directory: We can see that we are in the website directory. Since the challenge is about NGINX, we check its logs: We find the access.log file, so we can start analyzing it.

```bash
pwd
```

### analysis: Finding the Web Server Logs (command 2)

First, we check the current directory: We can see that we are in the website directory. Since the challenge is about NGINX, we check its logs: We find the access.log file, so we can start analyzing it.

```bash
ls /var/log/nginx/
```

### analysis: Analyzing the Access Log

We can take a look at the access log and see different requests. The log shows the IP address of the machine accessing the web server, the timestamp, and the requested URL. We can see requests to the website homepage, the login page, and the dashboard. Some requests also returned errors like 404 and 403.

```bash
cat /var/log/nginx/access.log
```

**Expected:** shows the IP address of the machine accessing the web server, the timestamp, and the requested URL.

### flag_recovery: Final Flag

The Flag is :

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/The NGX/The NGX.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/The%20NGX/The%20NGX.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
