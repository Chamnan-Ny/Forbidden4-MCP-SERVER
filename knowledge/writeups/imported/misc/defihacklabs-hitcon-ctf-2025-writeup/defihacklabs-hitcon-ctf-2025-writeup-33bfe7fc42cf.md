# Maximal Extractable Vuln

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2C5FF853A9F42302`
> Repository: DeFiHackLabs/hitcon-ctf-2025-writeup
> Original path: maximal-extractable-vuln/README.md
> Source: https://github.com/DeFiHackLabs/hitcon-ctf-2025-writeup/blob/aaacacedf4f091d9ae71bc3e2efb52ad5490a709/maximal-extractable-vuln/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A newly deployed, simple Uniswap V4 arbitrage contract has been identified 🤖

## Concept

A newly deployed, simple Uniswap V4 arbitrage contract has been identified 🤖

## Objective

Reproduce the documented solution for Maximal Extractable Vuln and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Launch a challenge server
- Access the challenge server

## Tools

netcat

## Phases

### analysis: Launch a challenge server

Set the FORKING_RPC_URL in compose.yaml to your mainnet RPC endpoint (for example, Alchemy) to deploy the challenge contract on a network forked from the Ethereum mainnet. Run:

```bash
make start-challenge-server-local
```

### analysis: Access the challenge server

Good luck!

```bash
nc localhost 31337
```

## Source

- Repository: `DeFiHackLabs/hitcon-ctf-2025-writeup`
- Path: `maximal-extractable-vuln/README.md`
- Commit: `aaacacedf4f091d9ae71bc3e2efb52ad5490a709`
- URL: https://github.com/DeFiHackLabs/hitcon-ctf-2025-writeup/blob/aaacacedf4f091d9ae71bc3e2efb52ad5490a709/maximal-extractable-vuln/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
