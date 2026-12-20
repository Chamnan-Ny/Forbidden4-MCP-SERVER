# Reporting Tools

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B9801F32EC35695E`
> Repository: 0xsyr0/Awesome-Cybersecurity-Handbooks
> Original path: handbooks/12_reporting_tools.md
> Source: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/12_reporting_tools.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Folder Structure on Operations Server Logging Markdown Meetings Obsidian

## Concept

Folder Structure on Operations Server Logging Markdown Meetings Obsidian

## Objective

Reproduce the documented solution for Reporting Tools and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Folder Structure on Operations Server
- Bash local IP address
- Bash external IP address
- ZSH local IP address

## Tools

curl, python, file, git

## Phases

### analysis: Folder Structure on Operations Server

Perform the documented Folder Structure on Operations Server step.

```bash
assessment_name
├── 0-operations
├── 1-osint
├── 2-recon
├── 3-targets
│   ├── domain_name
│   │   └── exfil
│   └── ip_hostname
│       └── exfil
├── 4-screenshots
│   └── YYYYMMDD_HHMM_IP_description.png
├── 5-payloads
├── 6-loot
├── 7-logs
└── README.md
```

### analysis: Bash local IP address

Perform the documented Bash local IP address step.

```bash
PS1="[`date  +"%Y-%m-%d %H:%M"`]\[\033[01;31m\] `ip a | grep -A 1 eth0 | grep inet | awk '{ print $2 }' | c
ut -d '/' -f 1`\[\033[00m\] \[\033[01;34m\]\w\[\033[00m\] \$ "
```

### analysis: Bash external IP address

Perform the documented Bash external IP address step.

```bash
PS1='[`date  +"%Y-%m-%d %H:%M"`]\[\033[01;31m\] `curl -s ifconfig.co`\[\033[00m\] \[\033[01;34m\]\w\[\033[00m\] \$ '
```

### analysis: ZSH local IP address

Perform the documented ZSH local IP address step.

```bash
PS1="[20%D %T] %B%F{red}$(ip a | grep -A 1 eth0 | grep inet | awk '{ print $2 }' | cut -d '/' -f 1)%f%b %B%F{blue}%1~%f%b $ "
```

### analysis: ZSH external IP address

Perform the documented ZSH external IP address step.

```bash
PS1="[20%D %T] %B%F{red}$(curl -s ifconfig.co)%f%b %B%F{blue}%1~%f%b $ "
```

### exploitation: PowerShell

For PowerShell paste it into the open terminal.

```bash
$IPv4 = Test-Connection -ComputerName (hostname) -Count 1  | Select -ExpandProperty IPV4Address; function prompt{ "PS" + " [$(Get-Date)] $IPv4> $(get-location) " }
```

### analysis: Logging using tee

Perform the documented Logging using tee step.

```bash
command args | tee .log
```

### analysis: Append to an existing log file

Perform the documented Append to an existing log file step.

```bash
command args | tee -a .log
```

### analysis: All commands logging using script utility

Perform the documented All commands logging using script utility step.

```bash
script .log
```

### analysis: Single command logging using script utility

Perform the documented Single command logging using script utility step.

```bash
script -c 'command args' .log
```

### analysis: Windows Logging Examples

Perform the documented Windows Logging Examples step.

```bash
Get-ChildItem -Path D: -File -System -Recurse | Tee-Object -FilePath "C:\temp\.txt" -Append | Out-File C:\temp\.txt
```

### analysis: Metasploit spool command

Perform the documented Metasploit spool command step.

```bash
msf> spool .log
```

## Source

- Repository: `0xsyr0/Awesome-Cybersecurity-Handbooks`
- Path: `handbooks/12_reporting_tools.md`
- Commit: `c5672bdd871a4f128abb237eaf677770874d5651`
- URL: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/12_reporting_tools.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
