# Kali Team CTF 26 - Robots (Web, 100 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F75C65176A643E1`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/KaliTeam-CTF-26/Web/kaliteam26_robots.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/KaliTeam-CTF-26/Web/kaliteam26_robots.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** CTF Archive
**Difficulty:** 

## Description

CTF: Kali Team - CTF 26 (private platform, kali-team.online) Category / Points: Web / 100 Solves: 249 at solve time Author: F4R3S Flag format: KaliTeam{...} Instance: http://68d4.chall.kali-team.online:8001/

## Concept

The key signal was the challenge name ("Robots") plus the robots.txt taunt pointing at crawler user-agents. The site's robots.txt is served dynamically by PHP and its content depends on the requesting User-Agent: Human User-Agent -> taunt (red herring, no flag) Googlebot User-Agent -> the "real" robots.txt, which contains the flag

## Objective

Reproduce the documented solution for Kali Team CTF 26 - Robots (Web, 100 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit
- Flag

## Tools

curl, file, git

## Phases

### exploitation: Exploit

Perform the documented Exploit step.

```bash
curl -s -A "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" \
  http://68d4.chall.kali-team.online:8001/robots.txt
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- User-Agent-dependent content switching on robots.txt (and any dynamic route).
- Red-herring propaganda text inside robots.txt is a deliberate distraction; look
- Always check response headers: X-Powered-By: PHP on robots.txt revealed it was

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/KaliTeam-CTF-26/Web/kaliteam26_robots.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/KaliTeam-CTF-26/Web/kaliteam26_robots.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
