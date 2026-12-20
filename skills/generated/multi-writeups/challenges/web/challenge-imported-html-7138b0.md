---
id: challenge-imported-html-7138b0
name: Imported HTML (ed54e0)
description: If a web page is creating a PDF using user controlled input, you can try to trick the bot that is creating the PDF into executing arbitrary JS code.\ So, if the PDF creator bot finds some kind of HTML tags, it is going to interpret them, and you can abuse this behaviour to cause a Server XSS. Please, notice that the tags don't work always, so you will need a different method to execute JS (for example, abusing Basic blind discovery, load a resource If the bot is accessing a file:// path, you will discover the internal path if not, you will at least have wich path the bot is accessing ')"/>
category: web
triggers: [imported html, xss, unknown, imported, html]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-f6dfc36fe9fb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-f6dfc36fe9fb.json` (`TECH-43507099A7C55786`)
**Source validation:** `imported`

## When to use

- Imported HTML
- xss
- Unknown

## Steps

### 1. Server Side XSS (Dynamic PDF)

If a web page is creating a PDF using user controlled input, you can try to trick the bot that is creating the PDF into executing arbitrary JS code.\ So, if the PDF creator bot finds some kind of HTML tags, it is going to interpret them, and you can abuse this behaviour to cause a Server XSS. Please, notice that the tags don't work always, so you will need a different method to execute JS (for example, abusing Basic blind discovery, load a resource If the bot is accessing a file:// path, you wil

**Expected:** ### SVG Any of the previous of following payloads may be used inside this SVG payload. One iframe accessing Burpcollab subdomain and another one accessing the metadata endpoint are put as examples. ... You can find a lot **other SVG payloads** in [**https://github.com/allanlw/svg-cheatsheet**](https://github.com/allanlw/svg-cheatsheet) ### Path disclosure ... ### Load an external script The best conformable way to exploit this vulnerability is to abuse the vulnerability to make the bot load a sc

### 2. Server Side XSS (Dynamic PDF) (command 2)

If a web page is creating a PDF using user controlled input, you can try to trick the bot that is creating the PDF into executing arbitrary JS code.\ So, if the PDF creator bot finds some kind of HTML tags, it is going to interpret them, and you can abuse this behaviour to cause a Server XSS. Please, notice that the tags don't work always, so you will need a different method to execute JS (for example, abusing Basic blind discovery, load a resource If the bot is accessing a file:// path, you wil

**Expected:** ### SVG Any of the previous of following payloads may be used inside this SVG payload. One iframe accessing Burpcollab subdomain and another one accessing the metadata endpoint are put as examples. ... You can find a lot **other SVG payloads** in [**https://github.com/allanlw/svg-cheatsheet**](https://github.com/allanlw/svg-cheatsheet) ### Path disclosure ... ### Load an external script The best conformable way to exploit this vulnerability is to abuse the vulnerability to make the bot load a sc

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
