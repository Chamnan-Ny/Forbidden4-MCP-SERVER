# SIFI - Of CORS I Can Help!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-002B6E6878D82D69`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/web/Of CORS I Can Help!/sifi/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/Of%20CORS%20I%20Can%20Help!/sifi/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

By looking at the challenge description, we quickly see that Jenny probably has read access to the flag. When we download the file, we see in src/main.py line 174 that the so helpful chatbot can't help us if the path starts with /flag. This seems to work "perfectly":

## Concept

By looking at the challenge description, we quickly see that Jenny probably has read access to the flag. When we download the file, we see in src/main.py line 174 that the so helpful chatbot can't help us if the path starts with /flag. This seems to work "perfectly":

## Objective

Reproduce the documented solution for SIFI - Of CORS I Can Help! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon/initial assessment

## Tools

python, file

## Phases

### recon: Recon/initial assessment

By looking at the challenge description, we quickly see that Jenny probably has read access to the flag. When we download the file, we see in src/main.py line 174 that the so helpful chatbot can't help us if the path starts with /flag. This seems to work "perfectly":

```python
if urlparse(final_url).path.startswith("/flag"):
    # Hide restricted pages from the chat preview while navigation continues.
    preview_text = 'Jenny: "I cannot disclose that here."'
```

**Expected:** we see in src/main.

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/web/Of CORS I Can Help!/sifi/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/Of%20CORS%20I%20Can%20Help!/sifi/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
