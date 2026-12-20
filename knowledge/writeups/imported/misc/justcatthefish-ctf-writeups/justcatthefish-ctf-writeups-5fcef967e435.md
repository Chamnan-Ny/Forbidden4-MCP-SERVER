# Kraken

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-289A61A1FB6E2B0C`
> Repository: justcatthefish/ctf-writeups
> Original path: 2023-04-14-PlaidCTF2023/rev_web_kraken/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/rev_web_kraken/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 04 14 PlaidCTF 2023
**Difficulty:** 

## Description

The challenge gives us a link to a webserver serving "NFTs" which upon clicking are retrieved from some hidden location. The flag image was hidden under a /private/Flag/ directory on the final webserver which would respond with Remote access to this file is disabled upon requesting. The network requests done during image retrieval are websocket connections with random looking binary traffic and originate from a wasm file. Upon decompilation in ghidra it ends up being a compiled go binary that has a userland network stack set up to estabilish a wireguard connection with the remote server through websocket as the main transport, and then sends a HTTP request to an internal webserver (thank you

## Concept

The challenge gives us a link to a webserver serving "NFTs" which upon clicking are retrieved from some hidden location. The flag image was hidden under a /private/Flag/ directory on the final webserver which would respond with Remote access to this file is disabled upon requesting. The network requests done during image retrieval are websocket connections with random looking binary traffic and originate from a wasm file. Upon decompilation in ghidra it ends up being a compiled go binary that has a userland network stack set up to estabilish a wireguard connection with the remote server through websocket as the main transport, and then sends a HTTP request to an internal webserver (thank you

## Objective

Reproduce the documented solution for Kraken and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, ghidra

## Phases

### exploitation: Solution

The challenge gives us a link to a webserver serving "NFTs" which upon clicking are retrieved from some hidden location. The flag image was hidden under a /private/Flag/ directory on the final webserver which would respond with Remote access to this file is disabled upon requesting. The network requests done during image retrieval are websocket connections with random looking binary traffic and originate from a wasm file. Upon decompilation in ghidra it ends up being a compiled go binary that ha

**Expected:** gives us a link to a webserver serving "NFTs" which upon clicking are retrieved from some hidden location.

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2023-04-14-PlaidCTF2023/rev_web_kraken/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/rev_web_kraken/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
