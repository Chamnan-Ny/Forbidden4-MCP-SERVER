# 3v@l picoCTF 2025 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-269B2E6FB5BF6054`
> Repository: url/picoctfsolutions-com-3d2e346adc
> Original path: https://picoctfsolutions.com/picoctf-2025-3v-l
> Source: https://picoctfsolutions.com/picoctf-2025-3v-l
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

ABC Bank's loan calculator naively feeds user input to Python's eval while blocking a short keyword list. Build around the filter to execute shell commands and read /flag.txt. Setup Open calculator Open DevTools (F12) > Elements and search the HTML/JS for banned or blacklist to see the exact filter logic. The blocklist sits in plain sight: substrings like os, eval, exec, import, ls, cat, /, flag, sh, system are rejected client-side, then sent to a server eval. Probe the filter: send os and watch it get rejected, then send 'o'+'s' and watch it pass. That confirms static substring matching with runtime concatenation as the bypass. Before reading /flag.txt, list the root with the obfuscated ls / to confirm the file actually lives there. bash bash

## Concept

ABC Bank's loan calculator naively feeds user input to Python's eval while blocking a short keyword list. Build around the filter to execute shell commands and read /flag.txt. Setup Open calculator Open DevTools (F12) > Elements and search the HTML/JS for banned or blacklist to see the exact filter logic. The blocklist sits in plain sight: substrings like os, eval, exec, import, ls, cat, /, flag, sh, system are rejected client-side, then sent to a server eval. Probe the filter: send os and watch it get rejected, then send 'o'+'s' and watch it pass. That confirms static substring matching with runtime concatenation as the bypass. Before reading /flag.txt, list the root with the obfuscated ls / to confirm the file actually lives there. bash bash

## Objective

Reproduce the documented solution for 3v@l picoCTF 2025 Solution and recover the flag.

## Prerequisites

- Reverse Shell GeneratorGenerate reverse shell payloads (bash, nc, python, perl, ruby, php, node, powershell) and matching listeners. Set host and port once, copy any variant.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

burpsuite, netcat, python, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Bypass the filterObservationThe calculator runs a keyword blocklist over input before handing it to Python's eval. That is static substring matching, so build the banned tokens at runtime with concatenation and chr() rather than typing them.Open DevTools and grep the JS for banned to see the exact rejected substrings. Probe with os (rejected) vs 'o'+'s' (accepted) to confirm static matching. Then bui

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-3d2e346adc`
- Path: `https://picoctfsolutions.com/picoctf-2025-3v-l`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-3v-l

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
