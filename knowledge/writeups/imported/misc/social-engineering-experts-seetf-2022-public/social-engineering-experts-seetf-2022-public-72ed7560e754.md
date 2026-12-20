# smart contracts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11E27F409BB4881A`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: smart-contracts/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/smart-contracts/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

Public seetf 2022 public write-up for smart contracts.

## Concept

Public seetf 2022 public write-up for smart contracts.

## Objective

Reproduce the documented solution for smart contracts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
docker run -it --rm  -v `pwd`/config:/root/.ethereum ethereum/client-go account new
echo "your keystore password" > `pwd`/config/password.txt
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
go install github.com/ethereum/go-ethereum/cmd/puppeth@latest # or download Geth & Tools from https://geth.ethereum.org/downloads/
puppeth
Please specify a network name to administer (no spaces, hyphens or capital letters please)
genesis
What would you like to do? (default = stats)
 1. Show network stats
 2. Configure new genesis
 3. Track new remote server
 4. Deploy network components
2
What would you like to do? (default = create)
 1. Create new genesis from scratch
 2. Import already existing genesis
1
Which consensus engine to use? (default = clique)
 1. Ethash - proof-of-work
 2. Clique - proof-of-authority
2
How many seconds should blocks take? (default = 15)
>
Which accounts are allowed to seal? (mandatory at least one)
0x # Enter the account address created in the previous step
Which accounts should be pre-funded? (advisable at least one)
0x # Enter the account address created in the previous step
Should the precompile-addresses (0x1 .. 0xff) be pre-funded with 1 wei? (advisable yes)
no
Specify your chain/network ID if you want an explicit one (default = random)
1337
What would you like to do? (default = stats)
 1. Show network stats
 2. Manage existing genesis
 3. Track new remote server
 4. Deploy network components
2
 1. Modify existing configurations
 2. Export genesis configurations
 3. Remove genesis configuration
2
Which folder to save the genesis specs into? (default = current)
  Will create genesis.json, genesis-aleth.json, genesis-harmony.json, genesis-parity.json
config
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
./run.sh
```

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `smart-contracts/README.md`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/smart-contracts/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
