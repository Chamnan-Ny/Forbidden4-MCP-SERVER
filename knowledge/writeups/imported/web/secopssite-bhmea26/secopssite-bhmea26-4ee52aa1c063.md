# Dead Drop -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6629C17819194821`
> Repository: secopssite/BHMEA26
> Original path: web/dead-drop.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/web/dead-drop.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

Your "custom CSS" is placed inside a block, but there's a style-context breakout: a payload that *looks* like a CSS comment is parsed by the HTML tokenizer as a raw-text close, letting you inject a new style block. With no JS available, you then leak the private pickup log's flag attribute with a CSS attribute-selector prefix oracle, one character per courier-bot visit.

## Concept

The string /*...*/ reads as a CSS comment to a naive filter, but the HTML parser sees and ends the raw-text element — so your middle block is live CSS in the same document as the secret.

## Objective

Reproduce the documented solution for Dead Drop -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y python3 && pip3 install flask requests

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- 2. Iterate with the courier bot

## Tools

curl, python

## Phases

### analysis: Analysis

The string /*...*/ reads as a CSS comment to a naive filter, but the HTML parser sees and ends the raw-text element — so your middle block is live CSS in the same document as the secret.

**Expected:** Breakout   : /*ATTACKER_CSS*/
Target     : the private pickup-log element's value attribute
Discovery  : CSS attribute selectors ([attr^="..."])
Exfil      : external background-image requests
Recovery   : prefix oracle over the value attribute (char by char)

### analysis: 2. Iterate with the courier bot

(solve.py + mock.py, an offline replica used to build the oracle, are in the folder.)

```bash
curl -s -X POST http://HOST/drop --data-urlencode "message=hi" --data-urlencode "css=$(python3 gen_css.py)"
# trigger the bot; exfil.py logs the matched char; append to `known`; repeat per position
```

## Source

- Repository: `secopssite/BHMEA26`
- Path: `web/dead-drop.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/web/dead-drop.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
