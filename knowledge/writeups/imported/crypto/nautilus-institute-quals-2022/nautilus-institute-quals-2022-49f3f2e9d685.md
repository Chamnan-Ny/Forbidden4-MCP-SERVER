# Teedium Wallet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E0C5F64FB4EC03B`
> Repository: Nautilus-Institute/quals-2022
> Original path: teedium-wallet/README.md
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/teedium-wallet/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Quals 2022
**Difficulty:** 

## Description

This script will run the challenge in a docker container

## Concept

This script will run the challenge in a docker container

## Objective

Reproduce the documented solution for Teedium Wallet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Run
- Build

## Tools

docker

## Phases

### analysis: Run

This script will run the challenge in a docker container

```bash
tar xvzf teedium_wallet_dist.tar.gz
cd secure-world-wallet
./docker_run.sh
```

### analysis: Build

Clone OPTEE-Build, build that, and

```bash
cd challenge
TA_DEV_KIT_DIR=/out/arm/export-ta_arm32> CROSS_COMPILE=/aarch32/bin/arm-linux-gnueabihf- make --no-builtin-variables
```

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `teedium-wallet/README.md`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/teedium-wallet/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
