# SQL Direct picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CEE07EDBD98F943F`
> Repository: url/picoctfsolutions-com-ad90c87dcc
> Original path: https://picoctfsolutions.com/picoctf-2022-sql-direct
> Source: https://picoctfsolutions.com/picoctf-2022-sql-direct
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

The challenge exposes a PostgreSQL instance with a single table called flags. Connect with psql, list the relations, and dump the flag. Setup Connect using the supplied command: psql -h saturn.picoctf.net -p 51070 -U postgres pico (password postgres ). List the tables with \dt and note the flags table. Select everything from the table, then verify the output matches picoCTF{...} before submitting. bash bash sql bash bash

## Concept

The challenge exposes a PostgreSQL instance with a single table called flags. Connect with psql, list the relations, and dump the flag. Setup Connect using the supplied command: psql -h saturn.picoctf.net -p 51070 -U postgres pico (password postgres ). List the tables with \dt and note the flags table. Select everything from the table, then verify the output matches picoCTF{...} before submitting. bash bash sql bash bash

## Objective

Reproduce the documented solution for SQL Direct picoCTF 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

nmap, sqlmap, strings, file, hydra

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. No injection here. The server hands you direct psql access with default credentials, so this is one SELECT away from the flag. If the connection rejects you with psql: error: connection to server ... password authentication failed , the credentials in the challenge prompt have been re-issued; reconnect with the new ones rather than guessing. The SQL Injection for CTF guide covers the actual injection cases (a

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-ad90c87dcc`
- Path: `https://picoctfsolutions.com/picoctf-2022-sql-direct`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-sql-direct

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
