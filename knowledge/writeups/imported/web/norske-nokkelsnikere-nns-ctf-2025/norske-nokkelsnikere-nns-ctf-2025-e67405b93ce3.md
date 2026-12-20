# Setup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04225637297B5A8C`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: challenges/web/enemies/src/admin-bot/README.md
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/web/enemies/src/admin-bot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

Public nns ctf 2025 write-up for Setup.

## Concept

Reproduce the documented solution for Setup and recover the flag.

## Objective

Reproduce the documented solution for Setup and recover the flag.

## Prerequisites

- Install: pip install poetry

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
pip install poetry
poetry install
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
poetry run python3 -m admin_bot
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
rm app.sqlite
```

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
pip install poetry
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
poetry run uvicorn backend:APP --header "Access-Control-Allow-Methods:POST,GET" --header "Access-Control-Allow-Origin:*" --header "Access-Control-Allow-Headers:*"
```

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `challenges/web/enemies/src/admin-bot/README.md`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/web/enemies/src/admin-bot/README.md
- Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/web/enemies/src/backend/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
