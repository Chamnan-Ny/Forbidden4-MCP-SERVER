# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F1DF28661EA47C0F`
> Repository: downunderctf/Challenges_2023_Public
> Original path: blockchain/eightfivefourfive/solve/solve.sh
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/blockchain/eightfivefourfive/solve/solve.sh
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

Using foundry tools https://book.getfoundry.sh/ Check status before solution retrieve the private string solve the challenge

## Concept

Using foundry tools https://book.getfoundry.sh/ Check status before solution retrieve the private string solve the challenge

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- miscellaneous

## Tools

curl

## Phases

### analysis: Review the documented script

Using foundry tools https://book.getfoundry.sh/ Check status before solution retrieve the private string solve the challenge

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```bash
# Using foundry tools https://book.getfoundry.sh/

RPC_URL=https://blockchain-eightfivefourfive-92cea86e4a6dfad6-eth.shoes-are-nice.ductf.dev:8545
API_URL=https://blockchain-eightfivefourfive-92cea86e4a6dfad6.shoes-are-nice.ductf.dev
PRIVATE_KEY=<REDACTED_SECRET> -s ${API_URL}/challenge | jq -r ".player_wallet.private_key")
CONTRACT_ADDRESS=$(curl -s ${API_URL}/challenge | jq -r ".contract_address")

# Check status before solution
is_solved=`cast call $CONTRACT_ADDRESS "isSolved()(bool)" --rpc-url ${RPC_URL}`
echo "Solved Status: $is_solved"

# retrieve the private string
string=`cast call $CONTRACT_ADDRESS "readTheStringHere()(string)" --rpc-url ${RPC_URL}`

# solve the challenge
cast send $CONTRACT_ADDRESS "solve_the_challenge(string)" "I can connect to the blockchain!" --private-key $PRIVATE_KEY --legacy --rpc-url ${RPC_URL}

is_solved=`cast call $CONTRACT_ADDRESS "isSolved()(bool)" --rpc-url ${RPC_URL}`
echo "Solved Status: $is_solved"

curl -s ${API_URL}/challenge/solve | jq  -r ".flag"
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `blockchain/eightfivefourfive/solve/solve.sh`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/blockchain/eightfivefourfive/solve/solve.sh

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
