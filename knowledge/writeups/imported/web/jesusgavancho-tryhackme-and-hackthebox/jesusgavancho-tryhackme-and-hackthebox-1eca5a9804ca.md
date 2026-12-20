# Olympus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F825AA16C58182F0`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Olympus.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Olympus.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Submit your flags here. Answer the questions below What is Flag 1? <REDACTED_FLAG>* What is Flag 2? <REDACTED_FLAG>* What is Flag 3? <REDACTED_FLAG>* What is Flag 4? The flag is located in /etc/ <REDACTED_FLAG>* [[Conti]]

## Concept

Submit your flags here. Answer the questions below What is Flag 1? <REDACTED_FLAG>* What is Flag 2? <REDACTED_FLAG>* What is Flag 3? <REDACTED_FLAG>* What is Flag 4? The flag is located in /etc/ <REDACTED_FLAG>* [[Conti]]

## Objective

Submit your flags here. Answer the questions below What is Flag 1? <REDACTED_FLAG>* What is Flag 2? <REDACTED_FLAG>* What is Flag 3? <REDACTED_FLAG>* What is Flag 4? The flag is located in /etc/ <REDACTED_FLAG>* [[Conti]]

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag submission

## Tools

nmap, dirb, sqlmap, wget, netcat, python, file, john, ltrace

## Phases

### flag_recovery: Flag submission

Submit your flags here. Answer the questions below What is Flag 1? <REDACTED_FLAG>* What is Flag 2? <REDACTED_FLAG>* What is Flag 3? <REDACTED_FLAG>* What is Flag 4? The flag is located in /etc/ <REDACTED_FLAG>* [[Conti]]

**Expected:** ┌──(witty㉿kali)-[~/Downloads]
└─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A -Pn
.----. .-. .-. .----..---.  .----. .---.   .--.  .-. .-.
| {}  }| { } |{ {__ {_   _}{ {__  /  ___} / {} \ |  `| |
| .-. \| {_} |.-._} } | |  .-._} }\     }/  /\  \| |\  |
`-' `-'`-----'`----'  `-'  `----'  `---' `-'  `-'`-' `-'
The Modern Day Port Scanner.
________________________________________
: https://discord.gg/GFrQsGy           :
: https://github.com/RustScan/RustScan :
 --------------------------------------
Real hackers hack time ⌛

[~] The config file is expected to be at "/home/witty/.rustscan.toml"
[~] Automatically increasing ulimit value to 5500.
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
Open {target_ip}:22
Open {target_ip}:80
[~] Starting Script(s)
[>] Script to be run Some("nmap -vvv -p {{port}} {{ip}}")

Host discovery disabled (-Pn). All addresses will be marked 'up' and scan times may be slower.
[~] Start

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Olympus.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Olympus.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
