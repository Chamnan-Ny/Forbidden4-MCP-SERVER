# SSTI1 picoCTF 2025 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-38C4C820E4099DCF`
> Repository: url/picoctfsolutions-com-fdf600adea
> Original path: https://picoctfsolutions.com/picoctf-2025-ssti1
> Source: https://picoctfsolutions.com/picoctf-2025-ssti1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

The announcement form renders unescaped Jinja2 templates, so you can access Python globals through the cycler object and execute shell commands. Setup Web Load the challenge URL and locate the text field that reflects arbitrary user input. Submit a harmless template (e.g., {{7*7}} ) to confirm server-side template execution. bash bash

## Concept

The announcement form renders unescaped Jinja2 templates, so you can access Python globals through the cycler object and execute shell commands. Setup Web Load the challenge URL and locate the text field that reflects arbitrary user input. Submit a harmless template (e.g., {{7*7}} ) to confirm server-side template execution. bash bash

## Objective

Reproduce the documented solution for SSTI1 picoCTF 2025 Solution and recover the flag.

## Prerequisites

- Reverse Shell GeneratorGenerate reverse shell payloads (bash, nc, python, perl, ruby, php, node, powershell) and matching listeners. Set host and port once, copy any variant.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

sqlmap, curl, netcat, python, pwntools, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Pop a shell via cyclerObservationThe probe {{7*7}} comes back as 49 rather than as text, so Jinja2 is evaluating input on the server. Reach the os module through the cycler gadget chain, which needs no import in the payload.Jinja exposes the cycler helper, whose init.globals dictionary contains the os module. Calling os.popen lets you run arbitrary commands from a template payload.bash{{ cycler.init.

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-fdf600adea`
- Path: `https://picoctfsolutions.com/picoctf-2025-ssti1`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-ssti1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
