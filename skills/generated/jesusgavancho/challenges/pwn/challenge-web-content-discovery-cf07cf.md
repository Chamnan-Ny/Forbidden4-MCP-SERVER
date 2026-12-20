---
id: challenge-web-content-discovery-cf07cf
name: web content discovery
description: CeWL is a curstom wordlist generator from websites.
category: pwn
triggers: [web content discovery, general, unknown, web, content, discovery]
tools: [gobuster, ffuf, feroxbuster, dirb, curl, python, file, john, git]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-2161c842c8c3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# web content discovery

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-2161c842c8c3.json` (`TECH-30F7E99CF88B6282`)
**Source validation:** `imported`

## When to use

- web content discovery
- general
- Unknown

## Steps

### 1. CeWL

CeWL is a curstom wordlist generator from websites.

```bash
# -d: Depth (default: 2)
# -w: Write the output to the file
cewl -d 3 https://example.com/ -w output.txt
```

### 2. SecLists

SecLists is a collection of multiple types of lists. They are usually located in */usr/share/seclsits/* in Linux.

```bash
less /usr/share/seclists/Discovery/Web-Content/common.txt
```

### 3. Ffuf

For bug bounty programs, set the ‘-t’ flag and the ‘-p’ flag to decrease requests per second. For fuzzing with numbers, we can use the following commands.

```bash
# Avoid rate limiting
# -rate: Request per second
# -t: The number of threads
ffuf -u https://example.com/FUZZ -w wordlist.txt -rate 1 -t 1

# FUZZ Variations
ffuf -u https://example.com/FUZZ -w wordlist.txt
ffuf -u https://example.com/.FUZZ -w wordlist.txt
ffuf -u https://example.com/FUZZ.txt -w wordlist.txt
ffuf -u https://example.com/FUZZ.php -w wordlist.txt
ffuf -u https://example.com/index.php?FUZZ=test -w wordlist.txt

# -X POST: Send POST requests
ffuf -u https://example.com/FUZZ -X POST -w wordlist.txt

# -t: Threads e.g. 5 threads
# -p: Pause N seconds per request e.g. 0.1 seconds
ffuf -u http://example.com/FFUF -w wordlist.txt -t 5 -p 0.1

# Custom header (-H)
ffuf -H "Cookie: key=value" -u https://example.com/FUZZ -w wordlist.txt

# -mc: Match HTTP statuc code
ffuf -u http://example.com/FUZZ -w wordlist.txt -mc 200
# 422 status code
ffuf -u https://example.com/FUZZ -w wordlist.txt -mc 422
# -ms: Match HTTP response size
ffuf -u http://example.com/FUZZ -w wordlist.txt -ms 1234
ffuf -u http://example.com/FUZZ -w wordlist.txt -ms 50-300

# -fc: Filter HTTP statuc code
ffuf -u http://example.com/FUZZ -w wordlist.txt -fc 302
# -fs: Filter HTTP response size
ffuf -u http://example.com/FUZZ -w wordlist.txt -fs 1234
ffuf -u http://example.com/FUZZ -w wordlist.txt -fs 50-300

# File extensions
ffuf -u https://example.com/FUZZ -e .html,.txt,.js,.php,.py,.asp,.json -w wordlist.txt
```

### 4. Ffuf (command 2)

For bug bounty programs, set the ‘-t’ flag and the ‘-p’ flag to decrease requests per second. For fuzzing with numbers, we can use the following commands.

```bash
for i in {0..255}; do echo $i; done | ffuf -u 'http://example.com/?id=FUZZ' -w -

seq 0 255 | ffuf -u 'http://example.com/?id=FUZZ' -w -
```

### 5. Dirsearch

Dirsearch is a web path scanner. For bug bounty programs, set the flag “-t” and “—max-rate” to decrease requests per second.

```bash
dirsearch -u https://example.com/

# -w: wordlist
dirsearch -u https://example.com/ -w wordlist.txt

# -t: number of threads
# --max-rate: max requests per second
dirsearch -u https://example.com/ -t 1 --max-rate=1

# -m: Method
dirsearch -m POST -u https://example.com/

# Extensions
dirsearch -u https://example.com -e html,txt,js,php,py,asp,json -w wordlist.txt
```

### 6. FeroxBuster

FeroxBuster is a recursive content discovery.

```bash
feroxbuster -u https://vulnerable.com

# Specify extensions (-x)
feroxbuster -u https://vulnerable.com -x html,js,php
# No recursion (-n)
feroxbuster -u https://vulnerable.com -n
# Custom header (-H)
feroxbuster -u https://vulnerable.com -H "Authorization=<REDACTED_SECRET> {token}"
```

### 7. Hakrawler

Hakrawler is a simple web crawler designed for quick discovery of endpoints and assets within a web application.

```bash
echo https://vulnerable.com | hakrawler
```

### 8. Framework Detection from Favicon

Get the information of the used framework from favicon. Then check what is the framework used in the website with the OWASP Favicon Database.

```bash
curl https://vulnerable.com/images/favicon.ico | md5sum
```

### 9. Parsing .DS_Store

ds_store_exp is a tool that parses .DS_Store file and downloads files recursively.

```bash
pip3 install ds-store
python3 ds_store_exp.py https://example.com/.DS_Store
```

## Placeholders to review

`FUZZ`, `POST`, `FFUF`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
