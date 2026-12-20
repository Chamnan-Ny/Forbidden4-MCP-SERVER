# SSTI2 picoCTF 2025 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8A06B43BBE76A9F3`
> Repository: url/picoctfsolutions-com-b66650b280
> Original path: https://picoctfsolutions.com/picoctf-2025-ssti2
> Source: https://picoctfsolutions.com/picoctf-2025-ssti2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

SSTI2 filters obvious characters, so the simple cycler trick no longer works. Pivot to attribute lookups (hex-escaped to bypass the blacklist) and import os through Flask's application object. Setup Web First confirm SSTI is alive: submit {{7*7}} . The page renders 49 just like SSTI1 . Then submit the SSTI1 payload "{{ cycler.init.globals.os.popen('id').read() }}". The server now replaces it with "Stop trying to break me >:(", which proves a keyword filter is in play. Grab the Flask exploitation gadget from payloadbox or your own notes and plan to hex-encode forbidden characters (replace each forbidden underscore with \x5f , etc.).

## Concept

SSTI2 filters obvious characters, so the simple cycler trick no longer works. Pivot to attribute lookups (hex-escaped to bypass the blacklist) and import os through Flask's application object. Setup Web First confirm SSTI is alive: submit {{7*7}} . The page renders 49 just like SSTI1 . Then submit the SSTI1 payload "{{ cycler.init.globals.os.popen('id').read() }}". The server now replaces it with "Stop trying to break me >:(", which proves a keyword filter is in play. Grab the Flask exploitation gadget from payloadbox or your own notes and plan to hex-encode forbidden characters (replace each forbidden underscore with \x5f , etc.).

## Objective

Reproduce the documented solution for SSTI2 picoCTF 2025 Solution and recover the flag.

## Prerequisites

- Reverse Shell GeneratorGenerate reverse shell payloads (bash, nc, python, perl, ruby, php, node, powershell) and matching listeners. Set host and port once, copy any variant.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

sqlmap, netcat, python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Abuse Flask's application globalsObservationThe cycler payload from SSTI1 comes back as 'Stop trying to break me' rather than rendered output, so a keyword blacklist is matching literal substrings. Reach os through a Flask-specific chain with hex-encoded attribute names so no banned string appears.Use the payloadbox gadget to drill into request.application.globals['builtins']'import'. Hex-encoding th

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-b66650b280`
- Path: `https://picoctfsolutions.com/picoctf-2025-ssti2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-ssti2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
