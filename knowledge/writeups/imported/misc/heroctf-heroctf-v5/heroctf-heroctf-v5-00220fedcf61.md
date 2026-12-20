# Melchain environment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E41E31FBD83A617C`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Blockchain/infra/deployer/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Blockchain/infra/deployer/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

Give an address 10 $MEL if it has less than 1.1 Check an address balance

## Concept

Give an address 10 $MEL if it has less than 1.1 Check an address balance

## Objective

Reproduce the documented solution for Melchain environment and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Run tests
- Run tests (command 2)
- Tasks
- Tasks (command 2)

## Phases

### analysis: Run tests

If you want to run it on the Melchain, provided you're running the endpoint :

```bash
npx hardhat test
```

### analysis: Run tests (command 2)

If you want to run it on the Melchain, provided you're running the endpoint :

```bash
npx hardhat test --network melchain
```

### analysis: Tasks

Give an address 10 $MEL if it has less than 1.1 Check an address balance

```bash
npx hardhat give_money --account [address] --network melchain
```

### analysis: Tasks (command 2)

Give an address 10 $MEL if it has less than 1.1 Check an address balance

```bash
npx hardhat give_money --account [address] --network melchain
```

### analysis: Run scripts

Deploy challenge by #

**Expected:** npx hardhat run scripts/deployx.js --network melchain

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Blockchain/infra/deployer/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Blockchain/infra/deployer/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
