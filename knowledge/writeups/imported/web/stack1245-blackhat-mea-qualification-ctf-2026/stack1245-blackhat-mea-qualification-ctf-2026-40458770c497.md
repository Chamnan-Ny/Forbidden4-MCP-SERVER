# Lumen

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0F84FD9C81DF105`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: web/Lumen/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Lumen/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** easy

## Description

This web challenge uses double URL decoding and a PHP input-limit warning to remove CSP and exfiltrate a value stored by the admin bot.

## Concept

The supplied source establishes the path filter, PHP settings, and report bot's localStorage use. The established payload was adapted to dynamic instance input and exact successful output.

## Objective

Reproduce the documented solution for Lumen and recover the flag.

## Prerequisites

- The supplied source establishes the path filter, PHP settings, and report bot's localStorage use. The established payload was adapted to dynamic instance input and exact successful output.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Core Analysis
- Solution and Reproduction
- Result

## Tools

python, file

## Phases

### analysis: Core Analysis

Split percent encoding is recombined by two decoding passes into a path character unseen by the filter. Exceeding the input-variable limit emits output before headers, preventing CSP from being applied, and an image error handler exfiltrates the localStorage value.

**Expected:** Bypass: split %3 + c... across double URL decoding
PHP limit: max_input_vars = 1000
Payload variables: 1001
Buffering: output_buffering = 0
Execution: img onerror
Source: localStorage.flag
Sink: /trace

### exploitation: Solution and Reproduction

../solve.py builds the bypass URL from the HTTP endpoint in ../instance.json, invokes the bot, and extracts the flag from the trace result.

```bash
python solve.py
```

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- A URL filter must model every decoding pass performed by the application.
- Response-header security also depends on pre-header output and runtime warnings.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `web/Lumen/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Lumen/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
