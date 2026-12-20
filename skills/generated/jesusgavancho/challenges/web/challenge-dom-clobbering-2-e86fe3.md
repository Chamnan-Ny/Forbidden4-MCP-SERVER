---
id: challenge-dom-clobbering-2-e86fe3
name: DOM Clobbering 2
description: Public write-up for DOM Clobbering 2.
category: web
triggers: [dom clobbering 2, sql_injection, unknown, dom, clobbering]
tools: [nmap, sqlmap, file]
artifacts: [.gif, .pdf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-obsidian-2bf43bd64434
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DOM Clobbering 2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-2bf43bd64434.json` (`TECH-67B180F98C5E7616`)
**Source validation:** `imported`

## When to use

- DOM Clobbering 2
- sql_injection
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** - Sometimes the CSRF tokens aren't validated, try sending a request without a token. - Sometimes the CSRF tokens are not mapped to the user, try using another user's token. - Sometimes the CSRF token's presence is required but the value can be left blank or random string of same length. - Sometimes the CSRF tokens do not have sufficient randomness, try guessing them. ## Ch5 - SQLi [sqlmap](https://github.com/sqlmapproject/sqlmap/wiki/Usage) - technique: BEUSTQ - dump: - `--current-user` - `--dbs

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Multi-functional webshells: https://github.com/b374k/b374k

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** We can upload files such as HTML or SVG to get XSS.

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: Bypassing protections: - Case sensitive blacklisting `pHp` - MIME content type `text/php` to `image/gif` - Bad extension checks: `.jpg.php` Upload this as `.htacess` file. It executes any file containing _php.gif as a valid PHP.

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** If you upload this as `.htacess` then any file with the extension `.lol` will execute as PHP.

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: Embedding code in images: http://www.thexifer.net Further reading - https://www.idontplaydarts.com/2012/06/encoding-web-shells-in-png-idat-chunks - http://soroush.secproject.com/downloadable/iis-semicolon-report.pdf ## Ch7 - Metasploit and web Metasploit modules - Auxiliary: scanning, fuzzing - Exploit: return a shell - Encoder: cloak, obfuscate - Payload: payload after exploit - Others: Nops, post-exploitation Metasploit for web

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
