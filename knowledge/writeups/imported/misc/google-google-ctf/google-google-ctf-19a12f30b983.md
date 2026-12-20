# Hackceler8 2023 Game

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F755C3991659272`
> Repository: google/google-ctf
> Original path: 2024/quals/misc-h8-teaser/attachments/hackceler8-2023/game/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/misc-h8-teaser/attachments/hackceler8-2023/game/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2024
**Difficulty:** 

## Description

1. Install prerequisites source ../my_venv/bin/activate mkfifo server_pipe nc -l 127.0.0.1 8888 server_pipe source ../my_venv/bin/activate python3 client.py 127.0.0.1 8888 --nopow

## Concept

1. Install prerequisites source ../my_venv/bin/activate mkfifo server_pipe nc -l 127.0.0.1 8888 server_pipe source ../my_venv/bin/activate python3 client.py 127.0.0.1 8888 --nopow

## Objective

Reproduce the documented solution for Hackceler8 2023 Game and recover the flag.

## Prerequisites

- Install: pip3 install -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps to run the game:
- Steps to run the game: (command 2)

## Tools

netcat, python

## Phases

### analysis: Steps to run the game:

1. Install prerequisites source ../my_venv/bin/activate mkfifo server_pipe nc -l 127.0.0.1 8888 server_pipe source ../my_venv/bin/activate python3 client.py 127.0.0.1 8888 --nopow

```bash
cd hackceler8-2023
python3 -m venv my_venv
cd game/
source ../my_venv/bin/activate
pip3 install -r requirements.txt

2. Run server (optional but good for testing cheat detection/etc.)
```

**Expected:** 3. Run client
...
If you want to run the client without a server, pass `--standalone` as additional argument.

4. Run client on the live server:

### analysis: Steps to run the game: (command 2)

1. Install prerequisites source ../my_venv/bin/activate mkfifo server_pipe nc -l 127.0.0.1 8888 server_pipe source ../my_venv/bin/activate python3 client.py 127.0.0.1 8888 --nopow

**Expected:** 3. Run client
...
If you want to run the client without a server, pass `--standalone` as additional argument.

4. Run client on the live server:

## Source

- Repository: `google/google-ctf`
- Path: `2024/quals/misc-h8-teaser/attachments/hackceler8-2023/game/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/misc-h8-teaser/attachments/hackceler8-2023/game/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
