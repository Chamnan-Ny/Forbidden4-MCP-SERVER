# Private Proof-of-Authority Ethereum Network

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A60246B78F45F71`
> Repository: qwaz/solved-hacking-problem
> Original path: Codegate/2022 Quals/nft/original/geth/README.md
> Source: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/Codegate/2022%20Quals/nft/original/geth/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

It is unfair that some CTF blockchain challenge players can cheat by searching back the blockchain history, where all the transactions of those who have solved the challenges are recorded. These dishonest players can solve the challenges simply by replaying the transactions. The root cause of this problem is that all data in the permissionless blockchain is public and everyone can fetch it by querying the specified RPC methods. So the idea of this project is to disable several RPC methods (e.g. eth_getBlockByHash, eth_getBlockByNumber) of an Ethereum POA node and then use it as the challenge server-side environment. In this way, players on the client side have no longer any access to the tra

## Concept

It is unfair that some CTF blockchain challenge players can cheat by searching back the blockchain history, where all the transactions of those who have solved the challenges are recorded. These dishonest players can solve the challenges simply by replaying the transactions. The root cause of this problem is that all data in the permissionless blockchain is public and everyone can fetch it by querying the specified RPC methods. So the idea of this project is to disable several RPC methods (e.g. eth_getBlockByHash, eth_getBlockByNumber) of an Ethereum POA node and then use it as the challenge server-side environment. In this way, players on the client side have no longer any access to the tra

## Objective

Reproduce the documented solution for Private Proof-of-Authority Ethereum Network and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usage
- Usage (command 2)
- Usage (command 3)

## Tools

git, docker

## Phases

### analysis: Usage

1. Clone the repository and navigate to current directory 2. Create a sealer account 3. Generate genesis config 4. Run docker container

```bash
docker run -it --rm  -v `pwd`/config:/root/.ethereum ethereum/client-go account new
echo "your keystore password" > `pwd`/config/password.txt
```

**Expected:** https://github.com/chainflag/eth-challenge-base.git
cd eth-challenge-base/geth

### analysis: Usage (command 2)

1. Clone the repository and navigate to current directory 2. Create a sealer account 3. Generate genesis config 4. Run docker container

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
>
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

**Expected:** https://github.com/chainflag/eth-challenge-base.git
cd eth-challenge-base/geth

### analysis: Usage (command 3)

1. Clone the repository and navigate to current directory 2. Create a sealer account 3. Generate genesis config 4. Run docker container

```bash
docker-compose up -d
```

**Expected:** https://github.com/chainflag/eth-challenge-base.git
cd eth-challenge-base/geth

## Source

- Repository: `qwaz/solved-hacking-problem`
- Path: `Codegate/2022 Quals/nft/original/geth/README.md`
- Commit: `8de44f41759a4a87c3603258f72c932c6dee9483`
- URL: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/Codegate/2022%20Quals/nft/original/geth/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
