# C2 Traffic and Protocol Analysis - Telegram Bot API for Evidence Recovery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B1C6AD9660DC924`
> Repository: ljagiello/ctf-skills
> Original path: ctf-malware/c2-and-protocols.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-malware/c2-and-protocols.md#telegram-bot-api-for-evidence-recovery
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Stomaker): Malware uses Telegram bot to exfiltrate stolen data.

## Concept

Apply the documented Telegram Bot API for Evidence Recovery technique when a challenge shows the same pattern.

## Objective

Apply the documented Telegram Bot API for Evidence Recovery technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- (Stomaker): Malware uses Telegram bot to exfiltrate stolen data.
- Telegram Bot API for Evidence Recovery

## Tools

python, file

## Phases

### analysis: Recognize Telegram Bot API for Evidence Recovery

(Stomaker): Malware uses Telegram bot to exfiltrate stolen data.

### exploitation: Telegram Bot API for Evidence Recovery

Apply the documented telegram bot api for evidence recovery technique with challenge-specific parameters and inspect the result.

```python
# If you have the bot API token from malware source:
import requests

TOKEN = "
# Get updates (message history)
r = requests.get(f"https://api.telegram.org//getUpdates")
# Download files sent to bot
file_id = "..."
r = requests.get(f"https://api.telegram.org//getFile?file_id={file_id}")
file_path = r.json()['result']['file_path']
requests.get(f"https://api.telegram.org/file//{file_path}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-malware/c2-and-protocols.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-malware/c2-and-protocols.md#telegram-bot-api-for-evidence-recovery

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
