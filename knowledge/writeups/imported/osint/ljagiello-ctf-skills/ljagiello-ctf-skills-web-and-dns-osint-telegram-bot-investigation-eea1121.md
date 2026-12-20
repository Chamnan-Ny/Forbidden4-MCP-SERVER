# Web and DNS OSINT - Telegram Bot Investigation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-30E0ADC2B8F137B3`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/web-and-dns.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#telegram-bot-investigation
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Forensic artifacts (browser history, chat logs) may reference Telegram bots that require active interaction.

## Concept

Apply the documented Telegram Bot Investigation technique when a challenge shows the same pattern.

## Objective

Apply the documented Telegram Bot Investigation technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Forensic artifacts (browser history, chat logs) may reference Telegram bots that require active interaction.
- Telegram Bot Investigation

## Tools

python, file

## Phases

### analysis: Recognize Telegram Bot Investigation

Forensic artifacts (browser history, chat logs) may reference Telegram bots that require active interaction.

### exploitation: Telegram Bot Investigation

Apply the documented telegram bot investigation technique with challenge-specific parameters and inspect the result.

```python
# Search browser history for Telegram URLs
import sqlite3
conn = sqlite3.connect("History")  # Edge/Chrome history DB
cur = conn.cursor()
cur.execute("SELECT url FROM urls WHERE url LIKE '%t.me/%'")
# Example: https://t.me/comrade404_bot
```

### analysis: Telegram Bot Investigation (implementation 2)

Apply the documented telegram bot investigation technique with challenge-specific parameters and inspect the result.

**Expected:** Bot: "TIER 1: Which account used for online search?"
-> Answer from Edge history showing Bing/Google searches

Bot: "TIER 2: Which account name did you change?"
-> Answer from Security event log (account rename events)

Bot: [Grants access] "Website: http://x.x.x.x:5000, Username: mehacker, Password: "

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/web-and-dns.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#telegram-bot-investigation

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
